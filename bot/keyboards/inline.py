"""Inline-клавиатуры: выбор, подтверждение, листание и действия над записью."""

from datetime import date

from aiogram.types import InlineKeyboardMarkup

from bot.models import Category, PaymentMethod


def categories_kb(items: list[Category]) -> InlineKeyboardMarkup:
    """Сетка категорий с кнопками Назад и Отмена."""
    # TODO (шаг 4): InlineKeyboardBuilder, callback_data=PickCallback(kind="category", id=...).pack().
    pass


def methods_kb(items: list[PaymentMethod]) -> InlineKeyboardMarkup:
    """Способы оплаты с кнопками Назад и Отмена."""
    # TODO (шаг 4): как categories_kb, но kind="method".
    pass


def comment_kb() -> InlineKeyboardMarkup:
    """[нет в плане] Шаг комментария: Пропустить, Назад, Отмена."""
    # TODO (шаг 4): кнопки на NavCallback.
    pass


def confirm_kb() -> InlineKeyboardMarkup:
    """Сохранить, Другая дата, Назад, Отмена."""
    # TODO (шаг 4): кнопки на NavCallback. Другая дата появится на шаге 5.
    pass


def month_kb(year: int, month: int) -> InlineKeyboardMarkup:
    """Листание месяцев и кнопка Excel."""
    # TODO (шаг 9): переход через границу года считать аккуратно.
    pass


def pagination_kb(page: int, has_next: bool) -> InlineKeyboardMarkup:
    """Страницы истории."""
    # TODO (шаг 6): кнопка назад только при page > 0, вперёд только при has_next.
    pass


def sub_reminder_kb(sub_id: int, for_date: date) -> InlineKeyboardMarkup:
    """[нет в плане] Кнопки напоминания: Оплачено и Пропустить."""
    # TODO (шаг 11): SubCallback(action=..., sub_id=sub_id, for_date=for_date.isoformat()).pack().
    pass


# TODO (шаг 8): клавиатуры направления долга, списка долгов и карточки долга.
