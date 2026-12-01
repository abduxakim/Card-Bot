"""Постоянное главное меню."""

from aiogram.types import ReplyKeyboardMarkup


def main_menu() -> ReplyKeyboardMarkup:
    """Первый ряд: Расход, Доход, Долг. Второй ряд: Отчёты и Ещё (решение T8)."""
    # TODO (шаг 3): собрать кнопки из констант texts.BTN_*.
    #   Подсказка: ReplyKeyboardBuilder, builder.adjust(3, 2), as_markup(resize_keyboard=True).
    pass
