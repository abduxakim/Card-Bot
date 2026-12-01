"""Типизированные данные кнопок.

Лимит Telegram: 64 байта на callback_data, поэтому храним только короткие значения и id.
Id из кнопки не доверенные: сервисы всегда проверяют их вместе с user_id.
"""

from aiogram.filters.callback_data import CallbackData


class PickCallback(CallbackData, prefix="pick"):
    """Выбор из списка: kind говорит, что выбрали, например 'category' или 'method'."""

    kind: str
    id: int


class NavCallback(CallbackData, prefix="nav"):
    """Навигация: action это 'back', 'cancel', 'skip' или 'save'."""

    action: str


class SubCallback(CallbackData, prefix="sub"):
    """Кнопки напоминания: action это 'paid' или 'skip'.

    for_date это строка ISO. Пример: sub:paid:123:2026-10-31, в 64 байта укладывается.
    FSM здесь не нужен, поэтому кнопка работает и после рестарта бота.
    """

    action: str
    sub_id: int
    for_date: str


# TODO (шаг 6): callback для страниц и операций истории, для подтверждения удаления.
# TODO (шаг 8): callback для карточки долга и погашения.
# TODO (шаг 9): callback для листания месяцев и кнопки Excel.
