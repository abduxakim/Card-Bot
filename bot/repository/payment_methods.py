"""SQL таблицы payment_methods."""

import aiosqlite

from bot.models import PaymentMethod


class PaymentMethodRepository:
    def __init__(self, conn: aiosqlite.Connection) -> None:
        self.conn = conn

    async def list_active(self, user_id: int) -> list[PaymentMethod]:
        """Активные способы оплаты владельца."""
        # TODO (шаг 4): SELECT с user_id и is_active = 1.
        pass

    async def get(self, user_id: int, method_id: int) -> PaymentMethod | None:
        """Способ оплаты владельца или None."""
        # TODO (шаг 4): SELECT по паре user_id и id.
        pass

    async def add_many(self, user_id: int, items: list[tuple[str, str]]) -> None:
        """Вставляет стартовые способы оплаты: (имя, тип)."""
        # TODO (шаг 3): conn.executemany с параметрами.
        pass

    async def add(self, user_id: int, name: str, type_: str) -> int:
        """[нет в плане] Нужен для handlers/settings.py: add_method."""
        # TODO (шаг 12): INSERT, вернуть новый id.
        pass

    async def set_active(self, user_id: int, method_id: int, active: bool) -> bool:
        """[нет в плане] Нужен для handlers/settings.py: toggle_method."""
        # TODO (шаг 12): UPDATE по паре user_id и id, вернуть rowcount > 0.
        pass
