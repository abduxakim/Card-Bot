"""Свой раннер миграций на PRAGMA user_version (решение T2)."""

from pathlib import Path

from bot.db.database import Database


async def apply_migrations(db: Database, directory: Path) -> int:
    """Применяет новые файлы миграций по порядку, возвращает их число."""
    # TODO (шаг 1): прочитать текущую версию: PRAGMA user_version.
    # TODO (шаг 1): собрать файлы вида 0001_init.sql, отсортировать, номер взять из имени.
    # TODO (шаг 1): для файлов с номером больше текущего выполнить conn.executescript(текст).
    #   executescript сам транзакцию не открывает, поэтому BEGIN, PRAGMA user_version = N
    #   и COMMIT написаны внутри файла миграции.
    # TODO (шаг 1): после файла проверить, что user_version равен N, иначе бросить ошибку.
    # TODO (шаг 1): при исключении делать ROLLBACK только если conn.in_transaction.
    #   Безусловный ROLLBACK падает с «cannot rollback - no transaction is active»
    #   и скрывает настоящую ошибку.
    # TODO (шаг 1): перед миграцией живой базы нужен бэкап: отката у раннера нет.
    pass
