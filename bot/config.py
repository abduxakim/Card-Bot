"""Настройки приложения из .env через pydantic-settings.
Подробное объяснение: Notion, страница Card Bot."""


from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Откуда читать настройки. Путь .env считается от папки запуска, а не от этого файла.
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

    # Обязательные: если их нет в .env, бот не стартует и пишет, чего не хватает.
    BOT_TOKEN: SecretStr  # в логах **********, настоящий токен: .get_secret_value()
    ALLOWED_USER_IDS: list[int]  # в .env только JSON: [111,222]
    ADMIN_ID: int  # получает бэкапы и может вызвать /backup

    # Необязательные: здесь значение по умолчанию, .env может его заменить.
    TIMEZONE: str = "Asia/Tashkent"
    DB_PATH: Path = Path("data/bot.db")
    BACKUP_DIR: Path = Path("data/backups")
    LOG_DIR: Path = Path("logs")

    # Своя проверка поля. ValueError внутри pydantic превращает в понятную ошибку с именем поля.
    @field_validator("TIMEZONE")
    @classmethod
    def validate_timezone(cls, value: str) -> str:
        try:
            ZoneInfo(value)
        except ZoneInfoNotFoundError:
            raise ValueError(f"Invalid timezone: {value}")
        return value


