"""Глобальный обработчик ошибок (шаг 3)."""

from aiogram import Router
from aiogram.types import ErrorEvent

router = Router(name="errors")


async def on_error(event: ErrorEvent) -> None:
    """Пишет traceback в лог, пользователю показывает короткое сообщение."""
    # TODO (шаг 3): @router.errors().
    # TODO (шаг 3): logging.exception: в лог уходит traceback без сумм и текста сообщения.
    # TODO (шаг 3): ответить texts.INTERNAL_ERROR без технических деталей.
    #   Объект для ответа лежит в event.update: это может быть message или callback_query.
    pass
