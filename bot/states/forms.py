"""Группы состояний FSM. Хранилище MemoryStorage: рестарт сбрасывает незавершённый ввод (T5)."""

from aiogram.fsm.state import State, StatesGroup


class OperationForm(StatesGroup):
    """Расход и доход: один сценарий, разница в наборе категорий и тексте."""

    amount = State()
    category = State()
    method = State()
    comment = State()
    confirm = State()


class DebtForm(StatesGroup):
    """Новый долг."""

    direction = State()
    person = State()
    amount = State()
    method = State()
    due_date = State()
    comment = State()
    confirm = State()


class RepayForm(StatesGroup):
    """Погашение долга."""

    amount = State()
    method = State()
    confirm = State()


class SubscriptionForm(StatesGroup):
    """Новая подписка."""

    name = State()
    amount = State()
    interval = State()
    next_date = State()
    category = State()
    method = State()
    confirm = State()


# TODO (шаг 12): состояния для ввода имени категории и способа оплаты в настройках.
