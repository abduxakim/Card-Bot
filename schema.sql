-- =====================================================================
--  card_bot: многопользовательская схема SQLite (версия 1)
--  Файл базы: bot.db
--  Запуск в Python:
--    conn.executescript(open("schema.sql", encoding="utf-8").read())
--  В проекте файл становится bot/db/migrations/0001_init.sql.
--
--  Скрипт пересоздаёт все таблицы. Если в transactions есть хотя бы
--  одна операция, он падает с ошибкой CHECK и ничего не меняет.
--
--  Деньги: INTEGER, целые сумы, float запрещён.
--  Дата и время: TEXT 'YYYY-MM-DD HH:MM:SS' в таймзоне из конфига.
--  Дата: TEXT 'YYYY-MM-DD'. Значения времени передаёт Python, DEFAULT нет.
-- =====================================================================

-- Настройка подключения: повторяйте на каждом соединении.
-- Вне транзакции, потому что внутри BEGIN эта команда не действует.
PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------------
-- Предохранитель: не даёт стереть реальные операции.
-- Первая строка нужна для файла без таблиц: иначе нечего считать.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS transactions (id INTEGER PRIMARY KEY);
CREATE TEMP TABLE IF NOT EXISTS schema_guard (
    no_operations INTEGER NOT NULL CHECK (no_operations = 1)
);
INSERT INTO schema_guard SELECT COUNT(*) = 0 FROM transactions;
DROP TABLE temp.schema_guard;

BEGIN;

-- Порядок важен: сначала таблицы, которые ссылаются на другие.
DROP VIEW  IF EXISTS debt_balances;
DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS debts;
DROP TABLE IF EXISTS subscriptions;
DROP TABLE IF EXISTS persons;
DROP TABLE IF EXISTS payment_methods;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS users;

-- ---------------------------------------------------------------------
-- Владелец данных
-- ---------------------------------------------------------------------

CREATE TABLE users (
    id           INTEGER PRIMARY KEY,
    telegram_id  INTEGER NOT NULL UNIQUE,
    name         TEXT    NOT NULL,
    created_at   TEXT    NOT NULL
                 CHECK (created_at IS strftime('%Y-%m-%d %H:%M:%S', created_at))
) STRICT;

-- ---------------------------------------------------------------------
-- Справочники пользователя.
-- UNIQUE (user_id, id) избыточен по смыслу, но обязателен технически:
-- только на такой ключ может указывать составной внешний ключ.
-- ---------------------------------------------------------------------

CREATE TABLE categories (
    id            INTEGER PRIMARY KEY,
    user_id       INTEGER NOT NULL REFERENCES users (id) ON DELETE RESTRICT,
    name          TEXT    NOT NULL,
    type          TEXT    NOT NULL CHECK (type IN ('expense', 'income')),
    is_mandatory  INTEGER NOT NULL DEFAULT 0 CHECK (is_mandatory IN (0, 1)),
    is_active     INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1)),
    UNIQUE (user_id, name, type),
    UNIQUE (user_id, id),
    CHECK (is_mandatory = 0 OR type = 'expense')  -- у дохода признака нет
) STRICT;

CREATE TABLE payment_methods (
    id         INTEGER PRIMARY KEY,
    user_id    INTEGER NOT NULL REFERENCES users (id) ON DELETE RESTRICT,
    name       TEXT    NOT NULL,
    type       TEXT    NOT NULL CHECK (type IN ('cash', 'card', 'other')),
    is_active  INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1)),
    UNIQUE (user_id, name),
    UNIQUE (user_id, id)
) STRICT;

CREATE TABLE persons (
    id       INTEGER PRIMARY KEY,
    user_id  INTEGER NOT NULL REFERENCES users (id) ON DELETE RESTRICT,
    name     TEXT    NOT NULL,
    UNIQUE (user_id, name),
    UNIQUE (user_id, id)
) STRICT;

-- ---------------------------------------------------------------------
-- Подписки.
-- billing_day: день списания. Для monthly и yearly обязателен,
-- для weekly пуст. Python берёт MIN(billing_day, дней в месяце),
-- поэтому 31 янв -> 28 фев -> 31 мар.
-- payment_method_id обязателен: кнопка «Оплачено» создаёт regular-операцию,
-- а ей нужен способ оплаты.
-- Подписку не удаляют, а выключают через is_active: операции ссылаются на неё.
-- last_reminded_for: за какую дату платежа уже напомнили.
-- last_reminded_on: в какой день отправили сообщение. Не даёт повторить
-- просроченное напоминание при втором запуске за день.
-- ---------------------------------------------------------------------

CREATE TABLE subscriptions (
    id                    INTEGER PRIMARY KEY,
    user_id               INTEGER NOT NULL REFERENCES users (id) ON DELETE RESTRICT,
    name                  TEXT    NOT NULL,
    amount                INTEGER NOT NULL CHECK (amount > 0),
    billing_interval      TEXT    NOT NULL
                          CHECK (billing_interval IN ('weekly', 'monthly', 'yearly')),
    billing_day           INTEGER CHECK (billing_day BETWEEN 1 AND 31),
    next_payment_date     TEXT    NOT NULL
                          CHECK (next_payment_date IS date(next_payment_date)),
    reminder_days_before  INTEGER NOT NULL DEFAULT 1 CHECK (reminder_days_before >= 0),
    last_reminded_for     TEXT    CHECK (last_reminded_for IS date(last_reminded_for)),
    last_reminded_on      TEXT    CHECK (last_reminded_on IS date(last_reminded_on)),
    category_id           INTEGER NOT NULL,
    payment_method_id     INTEGER NOT NULL,
    is_active             INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1)),
    comment               TEXT,
    UNIQUE (user_id, id),
    CHECK ((billing_interval = 'weekly') = (billing_day IS NULL)),
    FOREIGN KEY (user_id, category_id)
        REFERENCES categories (user_id, id) ON DELETE RESTRICT,
    FOREIGN KEY (user_id, payment_method_id)
        REFERENCES payment_methods (user_id, id) ON DELETE RESTRICT
) STRICT;

-- ---------------------------------------------------------------------
-- Долги. Остаток и статус не хранятся: их считает view debt_balances.
-- ---------------------------------------------------------------------

CREATE TABLE debts (
    id              INTEGER PRIMARY KEY,
    user_id         INTEGER NOT NULL REFERENCES users (id) ON DELETE RESTRICT,
    person_id       INTEGER NOT NULL,
    amount          INTEGER NOT NULL CHECK (amount > 0),
    debt_direction  TEXT    NOT NULL CHECK (debt_direction IN ('they_owe_me', 'i_owe')),
    created_at      TEXT    NOT NULL
                    CHECK (created_at IS strftime('%Y-%m-%d %H:%M:%S', created_at)),
    due_date        TEXT    CHECK (due_date IS date(due_date)),
    comment         TEXT,
    UNIQUE (user_id, id),
    FOREIGN KEY (user_id, person_id)
        REFERENCES persons (user_id, id) ON DELETE RESTRICT
) STRICT;

-- ---------------------------------------------------------------------
-- Операции: центральная таблица.
-- Все внешние ключи RESTRICT: удалить запись, на которую ссылается
-- история денег, нельзя. Долг удаляется только явным сервисом.
-- ---------------------------------------------------------------------

CREATE TABLE transactions (
    id                 INTEGER PRIMARY KEY,
    user_id            INTEGER NOT NULL REFERENCES users (id) ON DELETE RESTRICT,
    amount             INTEGER NOT NULL CHECK (amount > 0),
    direction          TEXT    NOT NULL CHECK (direction IN ('in', 'out')),
    transaction_kind   TEXT    NOT NULL DEFAULT 'regular'
                       CHECK (transaction_kind IN ('regular', 'debt_issue', 'debt_repayment')),
    category_id        INTEGER,
    payment_method_id  INTEGER,
    subscription_id    INTEGER,
    debt_id            INTEGER,
    occurred_at        TEXT    NOT NULL
                       CHECK (occurred_at IS strftime('%Y-%m-%d %H:%M:%S', occurred_at)),
    comment            TEXT,
    created_at         TEXT    NOT NULL
                       CHECK (created_at IS strftime('%Y-%m-%d %H:%M:%S', created_at)),

    -- regular: есть категория и способ оплаты, нет долга
    -- движение долга: есть долг, нет категории, способ оплаты необязателен
    CHECK (
        (transaction_kind = 'regular'
            AND category_id IS NOT NULL
            AND payment_method_id IS NOT NULL
            AND debt_id IS NULL)
     OR (transaction_kind <> 'regular'
            AND debt_id IS NOT NULL
            AND category_id IS NULL)
    ),

    -- Составные ключи: ссылка возможна только на запись того же user_id.
    -- Если вторая колонка NULL, SQLite ключ не проверяет, это и нужно.
    FOREIGN KEY (user_id, category_id)
        REFERENCES categories (user_id, id) ON DELETE RESTRICT,
    FOREIGN KEY (user_id, payment_method_id)
        REFERENCES payment_methods (user_id, id) ON DELETE RESTRICT,
    FOREIGN KEY (user_id, subscription_id)
        REFERENCES subscriptions (user_id, id) ON DELETE RESTRICT,
    FOREIGN KEY (user_id, debt_id)
        REFERENCES debts (user_id, id) ON DELETE RESTRICT
) STRICT;

-- ---------------------------------------------------------------------
-- Индексы. SQLite не индексирует внешние ключи сам.
-- Первая колонка везде user_id: запросы всегда идут по одному владельцу.
-- ---------------------------------------------------------------------

CREATE INDEX idx_tx_user_date     ON transactions (user_id, occurred_at);
CREATE INDEX idx_tx_category      ON transactions (user_id, category_id);
CREATE INDEX idx_tx_payment       ON transactions (user_id, payment_method_id);
CREATE INDEX idx_tx_subscription  ON transactions (user_id, subscription_id);
CREATE INDEX idx_tx_debt          ON transactions (user_id, debt_id);
CREATE INDEX idx_debts_person     ON debts (user_id, person_id);
CREATE INDEX idx_sub_category     ON subscriptions (user_id, category_id);
CREATE INDEX idx_sub_payment      ON subscriptions (user_id, payment_method_id);

-- ---------------------------------------------------------------------
-- Остаток долга считается при каждом чтении и не может устареть.
-- View не принимает параметры, поэтому отдаёт user_id: каждый запрос
-- к нему обязан содержать WHERE user_id = ?.
-- ---------------------------------------------------------------------

CREATE VIEW debt_balances AS
SELECT
    d.user_id,
    d.id,
    d.person_id,
    p.name                 AS person,
    d.debt_direction,
    d.amount               AS original_amount,
    d.repaid,
    d.amount - d.repaid    AS remaining_amount,
    CASE
        WHEN d.amount - d.repaid <= 0 THEN 'closed'
        WHEN d.repaid > 0             THEN 'partial'
        ELSE 'open'
    END                    AS status,
    d.created_at,
    d.due_date,
    d.comment
FROM (
    SELECT
        debts.*,
        (SELECT COALESCE(SUM(t.amount), 0)
           FROM transactions t
          WHERE t.user_id = debts.user_id
            AND t.debt_id = debts.id
            AND t.transaction_kind = 'debt_repayment') AS repaid
    FROM debts
) AS d
JOIN persons p ON p.user_id = d.user_id AND p.id = d.person_id;

-- Стартовых данных здесь нет: у справочников теперь есть владелец.
-- Их создаёт UserService.ensure_user при регистрации пользователя.

-- Внутри транзакции: версия меняется вместе со схемой или не меняется вовсе.
PRAGMA user_version = 1;

COMMIT;
