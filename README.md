# card_bot

Telegram-бот на aiogram 3.

## Запуск
1. Получите токен у @BotFather и впишите его в `.env` (`BOT_TOKEN=...`).
2. `.venv\Scripts\activate`
3. `python main.py`

Установка зависимостей заново: `pip install -r requirements.txt`



## Как устроен проект

Зависимости идут в одну сторону: `handlers → services → repository → db`.
В handlers нет SQL, в services нет объектов Telegram, repository не делает commit.
Первый аргумент каждого метода данных: `user_id`.

## Как работать с заготовками

Каждая задача помечена номером шага: ищи по проекту `TODO (шаг 4)`.
Комментарии в `requirements*.txt` и `.env.example` пиши только латиницей: pip и pydantic-settings
на Windows могут читать эти файлы в системной кодировке. В `.env.example` метка `TODO (step 0)`.
Пометка `[нет в плане]` значит, что этого не было в плане, но без этого код не сходится.
Обрати на неё внимание при проверке.

Заглушки с `pass` молча возвращают `None`. Новый роутер подключай в `bot/handlers/__init__.py`
только когда его обработчики написаны.

| Шаг | Что делаем | Где |
|---|---|---|
| 0 | logging, Settings (git, зависимости и `.gitignore` уже готовы) | `.env.example`, `main.py`, `bot/config.py` |
| 1 | База и миграции | `bot/db/` |
| 2 | Суммы и даты с тестами | `bot/utils/money.py`, `bot/utils/dates.py`, `tests/test_money.py`, `tests/test_dates.py` |
| 3 | Доступ, регистрация, меню, ошибки | `bot/middlewares/auth.py`, `bot/services/users.py`, `bot/handlers/start.py`, `bot/handlers/errors.py`, `bot/keyboards/reply.py` |
| 4 | Расход целиком | `bot/handlers/operations.py`, `bot/services/operations.py`, `bot/repository/transactions.py` |
| 5 | Доход и другая дата | `bot/handlers/operations.py` |
| 6 | История и удаление | `bot/handlers/history.py`, `bot/services/reports.py` |
| 7 | Планировщик и бэкап | `bot/scheduler/`, `bot/services/backup.py` |
| 8 | Долги | `bot/handlers/debts.py`, `bot/services/debts.py`, `bot/repository/debts.py` |
| 9 | Месячный отчёт | `bot/handlers/reports.py`, `bot/services/reports.py`, `bot/repository/reports.py` |
| 10 | Excel | `bot/services/export.py` |
| 11 | Подписки и напоминания | `bot/handlers/subscriptions.py`, `bot/services/subscriptions.py`, `bot/scheduler/jobs.py` |
| 12 | Настройки, антифлуд, логи | `bot/handlers/settings.py`, `bot/middlewares/throttling.py`, `bot/utils/logging.py` |
| 13 | Деплой на второй ПК | автозапуск, отключение сна, второй бот для разработки |

## Разработка

Сейчас бот запускается только на ноутбуке, поэтому хватает одного бота и одного токена.

Второй бот понадобится на шаге 13, когда основной будет постоянно работать на втором ПК.
Один токен работает только в одном процессе, иначе будет `TelegramConflictError`.
Поэтому на втором ПК в `.env` лежит токен основного бота, а на ноутбуке токен тестового,
которого заведёшь у BotFather. Код у них общий, разница только в `.env`.

Отдельно создавать базу не нужно: на каждом компьютере раннер миграций сам создаст
свой `data/bot.db`. Настоящие данные на втором ПК, проверочные на ноутбуке.

`schema.sql` пересоздаёт таблицы: на рабочей базе его не запускать.
