"""[нет в плане] Файла нет в дереве: нужен по той же причине, что и services/categories.py."""

from bot.db.database import Database
from bot.models import PaymentMethod


class PaymentMethodService:
    def __init__(self, db: Database) -> None:
        self.db = db

    async def list_active(self, user_id: int) -> list[PaymentMethod]:
        """[нет в плане] Способы оплаты для клавиатуры."""
        # TODO (шаг 4): вызвать PaymentMethodRepository.list_active.
        pass

    async def add(self, user_id: int, name: str, type_: str) -> int:
        """[нет в плане] Новый способ оплаты из настроек."""
        # TODO (шаг 12): обрезать пробелы, сравнить имена через casefold(), при дубле DuplicateNameError.
        pass

    async def set_active(self, user_id: int, method_id: int, active: bool) -> None:
        """[нет в плане] Скрывает способ оплаты или возвращает его."""
        # TODO (шаг 12): вызвать repository, при отсутствии записи NotFoundError.
        pass
