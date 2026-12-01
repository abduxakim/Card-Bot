"""Месячный отчёт и выгрузка в Excel (шаги 9 и 10)."""

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.models import User
from bot.services import Services

router = Router(name="reports")


async def open_report(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Отчёт за текущий месяц: «📊 Отчёты» или /report."""
    # TODO (шаг 9): текущий месяц взять из now_local, показать month_kb.
    pass


async def on_report_month(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Листание месяцев."""
    # TODO (шаг 9): services.reports.monthly, edit_text, callback.answer().
    pass


async def send_excel(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Кнопка «📥 Excel»."""
    # TODO (шаг 10): вызвать monthly_xlsx через asyncio.to_thread, он блокирует поток.
    # TODO (шаг 10): отправить BufferedInputFile через answer_document.
    pass
