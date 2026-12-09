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
        # NotFound: такой зоны нет (Asia/Nowhere). ValueError: строка вообще не имя зоны ("", "../etc").
        except (ZoneInfoNotFoundError, ValueError) as exc:
            raise ValueError(f"Invalid timezone: {value!r}") from exc
        return value

    # Проверка токена: pydantic пропускает пустую строку и заглушку, это ловим сами.
    @field_validator("BOT_TOKEN")
    @classmethod
    def validate_bot_token(cls, value: SecretStr) -> SecretStr:
        token_value = value.get_secret_value()
        if not token_value:
            raise ValueError("BOT_TOKEN is empty, put the token from @BotFather into .env")
        # in ищет подстроку: "put-your-token" найдётся внутри заглушки из .env.example.
        if "put-your-token" in token_value:
            raise ValueError("BOT_TOKEN is still the placeholder from .env.example")
        return value
       