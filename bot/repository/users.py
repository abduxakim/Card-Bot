"""SQL таблицы users. Единственный repository без user_id: это и есть таблица владельцев."""

import aiosqlite

from bot.models import User


class UserRepository:
    def __init__(self, conn: aiosqlite.Connection) -> None:
        self.conn = conn

    async def get_by_telegram_id(self, telegram_id: int) -> User | None:
        """Находит пользователя по id в Telegram."""
        # TODO (шаг 3): SELECT по telegram_id, строку превратить в User.
        pass

    async def create(self, telegram_id: int, name: str, created_at: str) -> User:
        """Создаёт пользователя. created_at уже строка из to_db()."""
        # TODO (шаг 3): INSERT и вернуть User с новым id (cursor.lastrowid).
        pass
