"""SQL таблицы transactions: центральная таблица денег."""

import aiosqlite

from bot.models import NewTransaction, Transaction


class TransactionRepository:
    def __init__(self, conn: aiosqlite.Connection) -> None:
        self.conn = conn

    async def insert(self, user_id: int, draft: NewTransaction) -> int:
        """Добавляет операцию, возвращает её id."""
        # TODO (шаг 4): INSERT всех полей draft плюс user_id, только через ?-параметры.
        pass

    async def get(self, user_id: int, tx_id: int) -> Transaction | None:
        """Одна операция владельца или None."""
        # TODO (шаг 6): SELECT по паре user_id и id.
        pass

    async def list_page(
        self, user_id: int, limit: int, offset: int
    ) -> list[Transaction]:
        """Страница истории, новые сверху."""
        # TODO (шаг 6): ORDER BY occurred_at DESC, id DESC, затем LIMIT и OFFSET.
        pass

    async def list_between(
        self, user_id: int, start: str, end: str
    ) -> list[Transaction]:
        """[нет в плане] Все операции периода: их ждёт ExportService.monthly_xlsx."""
        # TODO (шаг 10): условия occurred_at >= start и occurred_at < end.
        pass

    async def delete(self, user_id: int, tx_id: int) -> bool:
        """Удаляет операцию. True, если запись найдена."""
        # TODO (шаг 6): DELETE по паре user_id и id, вернуть rowcount > 0.
        pass

    async def count_repayments(self, user_id: int, debt_id: int) -> int:
        """Сколько погашений есть у долга."""
        # TODO (шаг 8): COUNT с transaction_kind = 'debt_repayment'.
        pass

    async def delete_debt_issue(self, user_id: int, debt_id: int) -> bool:
        """Удаляет операцию выдачи долга перед удалением самого долга."""
        # TODO (шаг 8): DELETE с debt_id и transaction_kind = 'debt_issue'.
        pass
