"""Антифлуд: ограничивает частоту событий от одного пользователя."""

from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject


class ThrottlingMiddleware(BaseMiddleware):
    def __init__(self, rate: float = 0.5) -> None:
        self.rate = rate  # минимальная пауза между событиями, секунды
        self.last_seen: dict[int, float] = {}

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        """Слишком частые события молча отбрасываются."""
        # TODO (шаг 12): сравнить time.monotonic() с last_seen[user_id].
        # TODO (шаг 12): словарь держать небольшим: старые записи удалять.
        pass
