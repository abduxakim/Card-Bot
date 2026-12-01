"""Слой services: бизнес-правила и границы транзакций. Объектов Telegram здесь нет.

Несколько записей идут только внутри async with self.db.transaction() as conn.
Репозитории создаются на этом conn: TransactionRepository(conn).

Services [нет в плане]: контейнер всех сервисов. План использует этот тип,
но файла для него не называет. Handlers получают его аргументом services.
"""

from dataclasses import dataclass
from pathlib import Path

from bot.db.database import Database
from bot.services.backup import BackupService
from bot.services.categories import CategoryService
from bot.services.debts import DebtService
from bot.services.export import ExportService
from bot.services.operations import OperationService
from bot.services.payment_methods import PaymentMethodService
from bot.services.reports import ReportService
from bot.services.subscriptions import SubscriptionService
from bot.services.users import UserService


@dataclass(frozen=True)
class Services:
    users: UserService
    categories: CategoryService
    payment_methods: PaymentMethodService
    operations: OperationService
    debts: DebtService
    subscriptions: SubscriptionService
    reports: ReportService
    export: ExportService
    backup: BackupService


def build_services(db: Database, db_path: Path, backup_dir: Path) -> Services:
    """Собирает все сервисы при старте."""
    # TODO (шаг 3): создать сервисы и вернуть Services(...).
    #   Если сервис ещё не написан, его заглушка всё равно создаётся без ошибок.
    # TODO (шаг 3): в main.py положить результат в dp["services"]:
    #   так aiogram передаст его в аргумент services каждого обработчика.
    pass
