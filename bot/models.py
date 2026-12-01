"""Модели данных: dataclass без логики, общий язык всех слоёв.

Здесь нет объектов Telegram и SQL, поэтому файл могут импортировать все слои.
Поля повторяют schema.sql. Деньги всегда int, float запрещён.

Три вида моделей:
- строка из базы: User, Category, Transaction...
- запись для INSERT: NewTransaction, NewDebt, NewSubscription. Время уже строка из to_db().
- черновик из handler: OperationDraft, DebtDraft, SubscriptionDraft. Время ещё datetime.
"""

from dataclasses import dataclass
from datetime import date, datetime

# --- Строки из базы -----------------------------------------------------------
# TODO (шаг 1): sqlite отдаёт 0/1, а здесь bool. Реши, где преобразовывать
# (подсказка: в repository, рядом с разбором строки).


@dataclass(frozen=True)
class User:
    id: int  # внутренний id, он же user_id во всех таблицах
    telegram_id: int  # id в Telegram, с ним сравнивается ALLOWED_USER_IDS
    name: str
    created_at: str


@dataclass(frozen=True)
class Category:
    id: int
    user_id: int
    name: str
    type: str  # 'expense' или 'income'
    is_mandatory: bool  # только у расхода
    is_active: bool


@dataclass(frozen=True)
class PaymentMethod:
    id: int
    user_id: int
    name: str
    type: str  # 'cash', 'card' или 'other'
    is_active: bool


@dataclass(frozen=True)
class Person:
    id: int
    user_id: int
    name: str


@dataclass(frozen=True)
class Transaction:
    id: int
    user_id: int
    amount: int
    direction: str  # 'in' или 'out'
    transaction_kind: str  # 'regular', 'debt_issue' или 'debt_repayment'
    category_id: int | None
    payment_method_id: int | None
    subscription_id: int | None
    debt_id: int | None
    occurred_at: str  # когда случилась операция
    comment: str | None
    created_at: str  # когда записана в бота


@dataclass(frozen=True)
class Debt:
    id: int
    user_id: int
    person_id: int
    amount: int
    debt_direction: str  # 'they_owe_me' или 'i_owe'
    created_at: str
    due_date: str | None
    comment: str | None


@dataclass(frozen=True)
class DebtBalance:
    """Строка view debt_balances: остаток считается при чтении и не устаревает."""

    user_id: int
    id: int
    person_id: int
    person: str
    debt_direction: str
    original_amount: int
    repaid: int
    remaining_amount: int
    status: str  # 'open', 'partial' или 'closed'
    created_at: str
    due_date: str | None
    comment: str | None


@dataclass(frozen=True)
class Subscription:
    id: int
    user_id: int
    name: str
    amount: int
    billing_interval: str  # 'weekly', 'monthly' или 'yearly'
    billing_day: int | None  # пусто только у weekly
    next_payment_date: str
    reminder_days_before: int
    last_reminded_for: str | None  # за какую дату платежа уже напомнили
    last_reminded_on: str | None  # в какой день отправили сообщение
    category_id: int
    payment_method_id: int
    is_active: bool
    comment: str | None


@dataclass(frozen=True)
class SubscriptionDue:
    """Строка для планировщика: telegram_id нужен, чтобы отправить сообщение."""

    id: int
    user_id: int
    telegram_id: int
    name: str
    amount: int
    next_payment_date: str


# --- Записи для INSERT: их принимает repository ---------------------------------


@dataclass(frozen=True)
class NewTransaction:
    amount: int
    direction: str
    transaction_kind: str
    occurred_at: str
    created_at: str
    category_id: int | None = None
    payment_method_id: int | None = None
    subscription_id: int | None = None
    debt_id: int | None = None
    comment: str | None = None


@dataclass(frozen=True)
class NewDebt:
    person_id: int
    amount: int
    debt_direction: str
    created_at: str
    due_date: str | None = None
    comment: str | None = None


@dataclass(frozen=True)
class NewSubscription:
    name: str
    amount: int
    billing_interval: str
    next_payment_date: str
    category_id: int
    payment_method_id: int
    billing_day: int | None = None
    reminder_days_before: int = 1
    comment: str | None = None


# --- Черновики: их собирает handler из данных FSM --------------------------------


@dataclass(frozen=True)
class OperationDraft:
    amount: int
    direction: str  # 'out' для расхода, 'in' для дохода
    category_id: int
    method_id: int  # обязателен: без него regular-операцию не сохранить
    occurred_at: datetime
    comment: str | None = None


@dataclass(frozen=True)
class DebtDraft:
    person_name: str  # сервис найдёт или создаст человека через get_or_create
    amount: int
    debt_direction: str
    at: datetime
    method_id: int | None = None  # у движения долга способ оплаты необязателен
    due_date: date | None = None
    comment: str | None = None


@dataclass(frozen=True)
class SubscriptionDraft:
    name: str
    amount: int
    billing_interval: str
    next_date: date  # billing_day сервис возьмёт из этой даты
    category_id: int
    method_id: int
    reminder_days_before: int = 1
    comment: str | None = None


# --- Отчёты ----------------------------------------------------------------------


@dataclass(frozen=True)
class Totals:
    income: int
    expense: int


@dataclass(frozen=True)
class CategoryTotal:
    category_id: int
    name: str
    is_mandatory: bool  # сумму по признаку считает сервис
    total: int


@dataclass(frozen=True)
class MethodTotal:
    method_id: int
    name: str
    total: int


@dataclass(frozen=True)
class DebtFlow:
    issued: int  # выдано за месяц
    repaid: int  # возвращено за месяц


@dataclass(frozen=True)
class MonthlyReport:
    year: int
    month: int
    totals: Totals
    by_category: list[CategoryTotal]
    by_method: list[MethodTotal]
    debt_flow: DebtFlow
    mandatory_total: int
    optional_total: int


@dataclass(frozen=True)
class HistoryPage:
    page: int
    items: list[Transaction]
    has_next: bool
