"""Месячные отчёты и история операций."""

from bot.db.database import Database
from bot.models import HistoryPage, MonthlyReport, Transaction

HISTORY_PAGE_SIZE = 10


class ReportService:
    def __init__(self, db: Database) -> None:
        self.db = db

    async def monthly(self, user_id: int, year: int, month: int) -> MonthlyReport:
        """Собирает отчёт за месяц."""
        # TODO (шаг 9): получить границы через month_bounds(year, month).
        # TODO (шаг 9): вызвать все методы ReportRepository.
        # TODO (шаг 9): сумму обязательных и необязательных посчитать здесь по by_category.
        pass

    async def history(self, user_id: int, page: int) -> HistoryPage:
        """Страница истории."""
        # TODO (шаг 6): запросить HISTORY_PAGE_SIZE + 1 строк: лишняя строка покажет has_next.
        pass

    async def month_rows(
        self, user_id: int, year: int, month: int
    ) -> list[Transaction]:
        """[нет в плане] Строки месяца для Excel."""
        # TODO (шаг 10): вызвать TransactionRepository.list_between.
        pass
