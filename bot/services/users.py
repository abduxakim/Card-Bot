"""Регистрация пользователя и стартовые справочники."""

from datetime import datetime

from bot.db.database import Database
from bot.models import User

# Стартовые данные живут здесь, а не в schema.sql: у справочников есть владелец,
# а при создании схемы его ещё нет.
STARTER_CATEGORIES: list[tuple[str, str, bool]] = [
    ("Обед", "expense", True),
    ("Транспорт", "expense", True),
    ("Подписки", "expense", True),
    ("Одежда", "expense", False),
    ("Спонтанные покупки", "expense", False),
    ("Зарплата", "income", False),
    ("Подработка", "income", False),
    ("Другие доходы", "income", False),
]
STARTER_METHODS: list[tuple[str, str]] = [
    ("Наличные", "cash"),
    ("HUMO", "card"),
    ("UZCARD", "card"),
]


class UserService:
    def __init__(self, db: Database) -> None:
        self.db = db

    async def ensure_user(self, telegram_id: int, name: str, at: datetime) -> User:
        """Находит пользователя или создаёт его со стартовыми справочниками."""
        # TODO (шаг 3): открыть self.db.transaction() и создать UserRepository(conn).
        # TODO (шаг 3): если пользователя нет: create, затем add_many для категорий и способов.
        #   Всё в одной транзакции: сбой откатит сразу всё, и пользователя без справочников не будет.
        # Проверка: 8 строк в categories (3 обязательные) и 3 строки в payment_methods.
        pass
