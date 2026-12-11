"""[нет в плане] Файла нет в дереве, но решение a006 вводит CategoryService.

Без него handlers не смогут получить список категорий: прямой доступ к repository им запрещён.
"""

from bot.db.database import Database
from bot.models import Category


class CategoryService:
    def __init__(self, db: Database) -> None:
        self.db = db

    async def list_active(self, user_id: int, type_: str) -> list[Category]:
        """[нет в плане] Категории для клавиатуры."""
        # TODO (шаг 4): вызвать CategoryRepository.list_active.
        pass

    async def add(self, user_id: int, name: str, type_: str, is_mandatory: bool) -> int:
        """[нет в плане] Новая категория из настроек."""
        # TODO (шаг 12): обрезать пробелы, сравнить имена через casefold(), при дубле DuplicateNameError.
        # TODO (шаг 12): у дохода is_mandatory всегда False.
        pass

    async def set_active(self, user_id: int, category_id: int, active: bool) -> None:
        """[нет в плане] Скрывает категорию или возвращает её."""
        # TODO (шаг 12): вызвать repository, при отсутствии записи NotFoundError.
        pass

    async def set_mandatory(
        self, user_id: int, category_id: int, mandatory: bool
    ) -> None:
        """Меняет признак обязательности. Запрещает признак у дохода."""
        # TODO (шаг 12): проверить тип категории, у дохода бросить WrongCategoryTypeError.
        pass
