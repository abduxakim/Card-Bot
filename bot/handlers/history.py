"""История операций и удаление (шаг 6)."""

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.models import User
from bot.services import Services

router = Router(name="history")


async def open_history(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Первая страница истории: «📜 История» или /history."""
    # TODO (шаг 6): services.reports.history(user.id, 0), показать pagination_kb.
    pass


async def on_history_page(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Листание страниц."""
    # TODO (шаг 6): edit_text вместо нового сообщения, в конце callback.answer().
    pass


async def open_operation(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Карточка одной операции."""
    # TODO (шаг 6): services.operations.get, None значит «нет такой записи».
    pass


async def on_delete_operation(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Удаление операции, всегда с подтверждением."""
    # TODO (шаг 6): сначала спросить «Удалить операцию на 50 000 сум?».
    # TODO (шаг 6): обработать DebtIssueDeleteError: отправить в карточку долга.
    # TODO (шаг 6): та же логика у кнопки «↩️ Отменить» в итоговом сообщении.
    pass
