"""Долги и погашения (шаг 8)."""

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.models import User
from bot.services import Services

router = Router(name="debts")


async def open_debts(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Экран «🤝 Долг» или /debts."""
    # TODO (шаг 8): кнопки: Новый долг, Мне должны, Я должен.
    pass


async def start_debt(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Начало сценария нового долга."""
    # TODO (шаг 8): перейти в DebtForm.direction.
    pass


async def on_debt_direction(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Выбор: мне должны или я должен."""
    # TODO (шаг 8): сохранить direction, показать людей или попросить имя.
    pass


async def on_person(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Имя человека. Новый человек создаётся в DebtService.create."""
    # TODO (шаг 8): обрезать пробелы, сохранить имя, перейти к сумме.
    pass


async def on_debt_amount(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Сумма долга."""
    # TODO (шаг 8): parse_amount, при ошибке остаться на шаге.
    # TODO (шаг 8): [нет в плане] в DebtForm есть method, due_date и comment,
    #   а обработчиков этих шагов в плане нет: допиши их здесь.
    pass


async def on_debt_confirm(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Подтверждение нового долга."""
    # TODO (шаг 8): собрать DebtDraft, вызвать services.debts.create.
    pass


async def open_debt(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Карточка долга: остаток и кнопка «💵 Погашение»."""
    # TODO (шаг 8): services.debts.get_balance, None значит «нет такой записи».
    # TODO (шаг 8): [нет в плане] кнопка отмены ошибочного долга с подтверждением,
    #   она вызывает services.debts.cancel.
    pass


async def start_repay(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Начало погашения: показать остаток."""
    # TODO (шаг 8): перейти в RepayForm.amount, добавить кнопку «Весь остаток».
    pass


async def on_repay_amount(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Сумма погашения."""
    # TODO (шаг 8): parse_amount, затем способ оплаты и подтверждение.
    # TODO (шаг 8): DebtOverpaidError показать как «⚠️ Остаток по долгу 30 000 сум».
    pass
