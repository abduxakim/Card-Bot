"""Белый список (T6) и загрузка пользователя.

Подключается как outer middleware на dp.update: стоит снаружи всех роутеров,
поэтому ни один обработчик не останется без проверки.
"""

from collections.abc import Awaitable, Callable
from typing import Any
from zoneinfo import ZoneInfo

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject


class AuthMiddleware(BaseMiddleware):
    def __init__(self, allowed_ids: set[int], tz: ZoneInfo) -> None:
        self.allowed_ids = allowed_ids
        self.tz = tz  # [нет в плане] ensure_user ждёт время регистрации

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        """Чужим молчит, своим кладёт User в data['user']."""
        # TODO (шаг 3): взять автора события из data.get("event_from_user").
        # TODO (шаг 3): автора нет или его id не в allowed_ids: записать в лог и вернуть None.
        #   Отвечать чужому нельзя: молчание не выдаёт, что бот работает.
        # TODO (шаг 3): вызвать services.users.ensure_user с now_local(self.tz)
        #   (services лежит в data) и положить результат в data["user"].
        # TODO (шаг 3): вернуть await handler(event, data).
        pass
