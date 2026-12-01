"""Долги и частичные погашения.

Куда идут деньги:
- they_owe_me (мне должны): выдача 'out', погашение 'in';
- i_owe (я должен): получение 'in', погашение 'out'.
База этого не проверяет, правило держит сервис.
"""

from datetime import datetime

from bot.db.database import Database
from bot.models import DebtBalance, DebtDraft, Person


class DebtService:
    def __init__(self, db: Database) -> None:
        self.db = db

    async def create(self, user_id: int, draft: DebtDraft) -> int:
        """В одной транзакции создаёт долг и операцию debt_issue."""
        # TODO (шаг 8): найти или создать человека через PersonRepository.get_or_create.
        # TODO (шаг 8): DebtRepository.insert, затем TransactionRepository.insert с kind='debt_issue'.
        #   Направление денег см. в шапке файла.
        pass

    async def repay(
        self, user_id: int, debt_id: int, amount: int, method_id: int, at: datetime
    ) -> DebtBalance:
        """Записывает погашение и возвращает новый остаток."""
        # TODO (шаг 8): в транзакции получить баланс, нет записи: NotFoundError.
        # TODO (шаг 8): если amount > remaining_amount, бросить DebtOverpaidError.
        # TODO (шаг 8): вставить операцию kind='debt_repayment', вернуть свежий баланс.
        pass

    async def cancel(self, user_id: int, debt_id: int) -> None:
        """Отменяет ошибочный долг. Вызывается только после подтверждения пользователя."""
        # TODO (шаг 8): если count_repayments > 0, бросить DebtHasRepaymentsError.
        # TODO (шаг 8): в одной транзакции delete_debt_issue, затем DebtRepository.delete.
        pass

    async def list_open(self, user_id: int, direction: str) -> list[DebtBalance]:
        """[нет в плане] Список для экрана долгов."""
        # TODO (шаг 8): вызвать DebtRepository.list_open.
        pass

    async def get_balance(self, user_id: int, debt_id: int) -> DebtBalance | None:
        """[нет в плане] Данные для карточки долга."""
        # TODO (шаг 8): вызвать DebtRepository.get_balance.
        pass

    async def list_persons(self, user_id: int) -> list[Person]:
        """[нет в плане] Люди для шага выбора человека."""
        # TODO (шаг 8): вызвать PersonRepository.list_all.
        pass
