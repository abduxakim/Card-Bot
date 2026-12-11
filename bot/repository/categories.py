"""SQL таблицы categories."""

import aiosqlite

from bot.models import Category


class CategoryRepository:
    def __init__(self, conn: aiosqlite.Connection) -> None:
        self.conn = conn

    async def list_active(self, user_id: int, type_: str) -> list[Category]:
        """Активные категории типа 'expense' или 'income'."""
        # TODO (шаг 4): SELECT с user_id, type и is_active = 1.
        pass

    async def get(self, user_id: int, category_id: int) -> Category | None:
        """Категория владельца или None."""
        # TODO (шаг 4): SELECT по паре user_id и id.
        pass

    async def add(self, user_id: int, name: str, type_: str, is_mandatory: bool) -> int:
        """Создаёт категорию, возвращает её id."""
        # TODO (шаг 12): INSERT. bool для is_mandatory записать как 0 или 1.
        pass

    async def add_many(self, user_id: int, items: list[tuple[str, str, bool]]) -> None:
        """Вставляет стартовые категории: (имя, тип, обязательная)."""
        # TODO (шаг 3): conn.executemany с параметрами.
        pass

    async def set_active(self, user_id: int, category_id: int, active: bool) -> None:
        """Скрывает категорию или возвращает её."""
        # TODO (шаг 12): UPDATE по паре user_id и id.
        # TODO (шаг 12): подумай, не вернуть ли bool, как в set_mandatory: так сервис узнает,
        #   что записи нет. В плане здесь None, а тест изоляции ждёт ответ на чужой id.
        pass

    async def set_mandatory(
        self, user_id: int, category_id: int, mandatory: bool
    ) -> bool:
        """Меняет признак обязательности. True, если запись найдена."""
        # TODO (шаг 12): UPDATE и cursor.rowcount > 0.
        pass
