from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    # TODO (шаг 3): добавить аргументы state, user: User, services: Services.
    # TODO (шаг 3): приветствие из texts.py и main_menu() вместо Hello World.
    await message.answer("Hello World!")


async def cmd_help(message: Message) -> None:
    """/help: что умеет бот и как вводить суммы."""
    # TODO (шаг 3): @router.message(Command("help"), StateFilter("*")).
    pass


async def cmd_menu(message: Message) -> None:
    """/menu: вернуть главное меню."""
    # TODO (шаг 3): ответить с main_menu().
    pass


async def cmd_cancel(message: Message, state: FSMContext) -> None:
    """/cancel: отменить текущий ввод."""
    # TODO (шаг 3): state.clear(), texts.CANCELLED, главное меню.
    pass


# TODO (шаг 3): кнопки меню «🤝 Долг», «📊 Отчёты», «⚙️ Ещё» и скрытая команда /backup для ADMIN_ID.
#   Всё это регистрируется раньше FSM и с StateFilter("*"). Ввод посреди сценария отменяется.
