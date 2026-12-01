"""Справочники пользователя: категории и способы оплаты (шаг 12)."""

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.models import User
from bot.services import Services

router = Router(name="settings")


async def open_settings(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Экран «⚙️ Ещё» или /settings."""
    # TODO (шаг 12): кнопки: Подписки, Категории, Способы оплаты, Помощь.
    pass


async def add_category(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Новая категория."""
    # TODO (шаг 12): спросить имя и тип, вызвать services.categories.add.
    pass


async def toggle_category(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Скрыть категорию или вернуть её."""
    # TODO (шаг 12): вызвать services.categories.set_active.
    pass


async def toggle_mandatory(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """[нет в плане] Карта кнопок обещает «обязательная или нет», обработчика в плане нет."""
    # TODO (шаг 12): вызвать services.categories.set_mandatory.
    pass


async def add_method(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Новый способ оплаты."""
    # TODO (шаг 12): спросить имя, вызвать services.payment_methods.add.
    pass


async def toggle_method(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Скрыть способ оплаты или вернуть его."""
    # TODO (шаг 12): вызвать services.payment_methods.set_active.
    pass
