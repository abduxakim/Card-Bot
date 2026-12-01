"""SQL таблицы persons: люди для долгов."""

import aiosqlite

from bot.models import Person


class PersonRepository:
    def __init__(self, conn: aiosqlite.Connection) -> None:
        self.conn = conn

    async def list_all(self, user_id: int) -> list[Person]:
        """Все люди владельца."""
        # TODO (шаг 8): SELECT с user_id, сортировка по имени.
        pass

    async def get_or_create(self, user_id: int, name: str) -> Person:
        """Находит человека или создаёт его."""
        # TODO (шаг 8): INSERT ... ON CONFLICT (user_id, name) DO NOTHING, затем SELECT.
        #   После DO NOTHING lastrowid ненадёжен, поэтому читай строку отдельным запросом.
        pass
