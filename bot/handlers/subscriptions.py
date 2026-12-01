"""Подписки и ответы на напоминания (шаг 11)."""

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.keyboards.callbacks import SubCallback
from bot.models import User
from bot.services import Services

router = Router(name="subscriptions")


async def open_subscriptions(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Список подписок: «🔁 Подписки» или /subs."""
    # TODO (шаг 11): services.subscriptions.list_active, пустой список: подсказка и «➕ Добавить».
    pass


async def start_subscription(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Начало сценария новой подписки."""
    # TODO (шаг 11): перейти в SubscriptionForm.name.
    # TODO (шаг 11): [нет в плане] обработчиков остальных шагов SubscriptionForm в плане нет.
    pass


async def on_sub_paid(
    callback: CallbackQuery, callback_data: SubCallback, user: User, services: Services
) -> None:
    """Кнопка «✅ Оплачено». FSM не нужен: всё лежит в callback_data."""
    # TODO (шаг 11): date.fromisoformat(callback_data.for_date), вызвать mark_paid.
    # TODO (шаг 11): None значит, что уже нажимали: ответить без новой записи.
    pass


async def on_sub_skip(
    callback: CallbackQuery, callback_data: SubCallback, user: User, services: Services
) -> None:
    """Кнопка «⏭ Пропустить»: дата сдвигается, расхода нет."""
    # TODO (шаг 11): вызвать skip, False значит, что уже нажимали.
    pass
