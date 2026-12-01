"""Сценарий ввода расхода и дохода (шаги 4 и 5).

amount -> category -> method -> comment -> confirm.
Доход идёт тем же путём: разница только в категориях и тексте.
Handler принимает событие, вызывает сервис, отвечает. SQL здесь нет.

Обработчики пока не зарегистрированы: декораторы @router.* добавишь сам.
"""

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.keyboards.callbacks import NavCallback, PickCallback
from bot.models import User
from bot.services import Services

router = Router(name="operations")


async def start_expense(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Кнопка «💸 Расход» или /expense: начало сценария."""
    # TODO (шаг 4): @router.message(F.text == texts.BTN_EXPENSE) и команда /expense.
    #   Регистрировать с StateFilter("*"), иначе посреди ввода кнопка попадёт в разбор суммы.
    # TODO (шаг 4): state.clear(), записать direction='out', перейти в OperationForm.amount.
    pass


async def start_income(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Кнопка «💰 Доход» или /income: тот же сценарий с direction='in'."""
    # TODO (шаг 5): вынеси общую часть из start_expense.
    pass


async def on_amount(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Шаг 1: сумма текстом."""
    # TODO (шаг 4): @router.message(OperationForm.amount).
    # TODO (шаг 4): parse_amount(message.text), при AmountError остаться на шаге: texts.BAD_AMOUNT.
    # TODO (шаг 4): сохранить сумму в state, показать categories_kb.
    #   Категории приходят из services.categories.list_active.
    pass


async def on_category(
    callback: CallbackQuery,
    callback_data: PickCallback,
    state: FSMContext,
    user: User,
    services: Services,
) -> None:
    """Шаг 2: выбор категории."""
    # TODO (шаг 4): @router.callback_query(OperationForm.category, PickCallback.filter()).
    # TODO (шаг 4): сохранить id, показать methods_kb, вызвать callback.answer().
    pass


async def on_method(
    callback: CallbackQuery,
    callback_data: PickCallback,
    state: FSMContext,
    user: User,
    services: Services,
) -> None:
    """Шаг 3: выбор способа оплаты."""
    # TODO (шаг 4): сохранить id, спросить комментарий, показать comment_kb.
    pass


async def on_comment(
    message: Message, state: FSMContext, user: User, services: Services
) -> None:
    """Шаг 4: комментарий текстом."""
    # TODO (шаг 4): обрезать до 200 символов, показать карточку и confirm_kb.
    #   Текст пользователя выводить через html.quote().
    pass


async def skip_comment(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Шаг 4: кнопка «⏭ Пропустить»."""
    # TODO (шаг 4): комментарий None, дальше как в on_comment.
    pass


async def on_confirm(
    callback: CallbackQuery, state: FSMContext, user: User, services: Services
) -> None:
    """Шаг 5: кнопка «✅ Сохранить»."""
    # TODO (шаг 4): собрать OperationDraft из state.get_data().
    # TODO (шаг 4): вызвать services.operations.add(user.id, draft).
    # TODO (шаг 4): state.clear(), edit_text с итогом, callback.answer().
    pass


async def on_back(
    callback: CallbackQuery,
    callback_data: NavCallback,
    state: FSMContext,
    user: User,
    services: Services,
) -> None:
    """Кнопка «⬅️ Назад»: шаг назад, данные сохраняются."""
    # TODO (шаг 4): карту «шаг -> предыдущий шаг» держать в одном месте.
    pass


async def on_cancel(callback: CallbackQuery, state: FSMContext) -> None:
    """Кнопка «❌ Отмена»: ничего не записано."""
    # TODO (шаг 4): state.clear(), написать texts.CANCELLED, показать меню.
    pass


# TODO (шаг 5): обработчик кнопки «📅 Другая дата» и ввода даты.
