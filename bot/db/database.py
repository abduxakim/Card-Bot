"""Database: выдаёт подключения и открывает транзакции.

Правило: своё подключение на каждую транзакцию, а не одно на всё приложение.
Иначе транзакции разных пользователей и планировщика смешаются.
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

import aiosqlite


class Database:
    def __init__(self, path: Path) -> None:
        self.path = path

    @asynccontextmanager
    async def connect(self) -> AsyncIterator[aiosqlite.Connection]:
        """Открывает подключение с настройками проекта и закрывает его в конце."""
        # TODO (шаг 1): открыть aiosqlite.connect(self.path, isolation_level=None).
        #   isolation_level=None отключает скрытые транзакции: их открывает только transaction().
        # TODO (шаг 1): выполнить PRAGMA foreign_keys = ON и PRAGMA busy_timeout.
        #   foreign_keys действует только на одно подключение: без него составные ключи
        #   не защищают от ссылок на чужие записи.
        # TODO (шаг 1): поставить conn.row_factory = aiosqlite.Row.
        # TODO (шаг 1): отдать conn через yield и закрыть в finally.
        # Проверка: PRAGMA foreign_keys должен вернуть 1.
        pass

    @asynccontextmanager
    async def transaction(self) -> AsyncIterator[aiosqlite.Connection]:
        """Подключение с открытой транзакцией: COMMIT в конце, ROLLBACK при ошибке."""
        # TODO (шаг 1): взять подключение через self.connect().
        # TODO (шаг 1): выполнить BEGIN IMMEDIATE, а не BEGIN. Сервис сначала читает, потом пишет,
        #   и две обычные транзакции могут получить «database is locked», busy_timeout тут не спасёт.
        # TODO (шаг 1): yield conn, затем COMMIT. При исключении ROLLBACK и raise.
        pass

    async def enable_wal(self) -> None:
        """[нет в плане] Включает WAL один раз при старте, до миграций."""
        # TODO (шаг 1): PRAGMA journal_mode = WAL. Внутри транзакции миграции он не меняется,
        #   поэтому вызывать отдельно. Сейчас база в режиме delete.
        pass
