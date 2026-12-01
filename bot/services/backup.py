"""Бэкап базы и очистка старых копий."""

from pathlib import Path

KEEP_BACKUPS = 14


class BackupService:
    def __init__(self, db_path: Path, backup_dir: Path) -> None:
        self.db_path = db_path
        self.backup_dir = backup_dir

    async def create(self) -> Path:
        """Делает копию базы, возвращает путь к файлу."""
        # TODO (шаг 7): использовать backup API (sqlite3.Connection.backup).
        #   Простой copy при WAL ненадёжен: часть данных лежит в файле -wal.
        # TODO (шаг 7): запускать через asyncio.to_thread, чтобы не блокировать бота.
        pass

    async def prune(self, keep: int = KEEP_BACKUPS) -> None:
        """Удаляет старые копии, оставляет последние keep штук."""
        # TODO (шаг 7): отсортировать файлы папки по имени с датой, лишние удалить.
        pass
