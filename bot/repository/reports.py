"""SQL для отчётов.

Правило: доход и расход считаются только по transaction_kind = 'regular', иначе выдача
и возврат долга попадут в расходы. Период задаётся условиями occurred_at >= start и < end.
"""

import aiosqlite

from bot.models import CategoryTotal, DebtFlow, MethodTotal, Totals


class ReportRepository:
    def __init__(self, conn: aiosqlite.Connection) -> None:
        self.conn = conn

    async def totals(self, user_id: int, start: str, end: str) -> Totals:
        """Доходы и расходы за период, только regular."""
        # TODO (шаг 9): SUM с разбивкой по direction. Пустой период должен дать 0, а не None.
        pass

    async def by_category(
        self, user_id: int, start: str, end: str
    ) -> list[CategoryTotal]:
        """Разбивка по категориям вместе с is_mandatory."""
        # TODO (шаг 9): JOIN categories, GROUP BY категории.
        pass

    async def by_method(self, user_id: int, start: str, end: str) -> list[MethodTotal]:
        """Разбивка по способам оплаты."""
        # TODO (шаг 9): JOIN payment_methods, GROUP BY способа оплаты.
        pass

    async def debt_flow(self, user_id: int, start: str, end: str) -> DebtFlow:
        """Выдано и возвращено за месяц."""
        # TODO (шаг 9): считать по transaction_kind 'debt_issue' и 'debt_repayment'.
        pass
