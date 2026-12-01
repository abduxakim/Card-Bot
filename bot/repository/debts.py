"""SQL таблицы debts и view debt_balances."""

import aiosqlite

from bot.models import DebtBalance, NewDebt


class DebtRepository:
    def __init__(self, conn: aiosqlite.Connection) -> None:
        self.conn = conn

    async def insert(self, user_id: int, draft: NewDebt) -> int:
        """Добавляет долг, возвращает его id."""
        # TODO (шаг 8): INSERT всех полей draft плюс user_id.
        pass

    async def list_open(self, user_id: int, direction: str) -> list[DebtBalance]:
        """Открытые долги из view debt_balances."""
        # TODO (шаг 8): SELECT * FROM debt_balances
        #   WHERE user_id = ? AND debt_direction = ? AND status <> 'closed'.
        #   View не принимает параметры, фильтр по user_id обязателен в самом запросе.
        pass

    async def get_balance(self, user_id: int, debt_id: int) -> DebtBalance | None:
        """Остаток одного долга или None."""
        # TODO (шаг 8): SELECT из debt_balances по паре user_id и id.
        pass

    async def delete(self, user_id: int, debt_id: int) -> bool:
        """Удаляет долг. Упадёт, если остались операции: ключ стоит с RESTRICT."""
        # TODO (шаг 8): DELETE по паре user_id и id, вернуть rowcount > 0.
        pass
