"""Расходы и доходы."""

from bot.db.database import Database
from bot.models import OperationDraft, Transaction


class OperationService:
    def __init__(self, db: Database) -> None:
        self.db = db

    async def add(self, user_id: int, draft: OperationDraft) -> int:
        """Проверяет категорию и способ оплаты, сохраняет операцию."""
        # TODO (шаг 4): в self.db.transaction() получить категорию и способ оплаты по user_id.
        #   Нет записи: NotFoundError. Защищает база, а проверка нужна ради понятного текста.
        # TODO (шаг 4): тип категории должен подходить к direction, иначе WrongCategoryTypeError.
        #   Это база не проверяет.
        # TODO (шаг 4): собрать NewTransaction с kind='regular', время через to_db(), вызвать insert.
        pass

    async def get(self, user_id: int, tx_id: int) -> Transaction | None:
        """[нет в плане] Операция для карточки в истории."""
        # TODO (шаг 6): вызвать TransactionRepository.get.
        pass

    async def delete(self, user_id: int, tx_id: int) -> None:
        """Удаляет операцию. Выдачу долга не удаляет: она отменяется из карточки долга."""
        # TODO (шаг 6): в транзакции получить операцию, нет записи: NotFoundError.
        # TODO (шаг 8): если kind == 'debt_issue', бросить DebtIssueDeleteError.
        pass
