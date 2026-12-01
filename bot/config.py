import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# TODO (шаг 0): заменить код выше на Settings из pydantic-settings (решение T3).
#   pydantic-settings уже установлен. Что должно получиться:
#
#   class Settings(BaseSettings):
#       model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
#
#       BOT_TOKEN: str                # TODO: скрыть из логов и repr, подсказка: SecretStr
#       ALLOWED_USER_IDS: list[int]   # без значения по умолчанию: бот не стартует без списка
#       ADMIN_ID: int                 # кому уходят бэкапы и кто может вызвать /backup
#       TIMEZONE: str = "Asia/Tashkent"
#       DB_PATH: Path = Path("data/bot.db")
#       BACKUP_DIR: Path = Path("data/backups")
#       LOG_DIR: Path = Path("logs")
#
#   В .env список пиши как JSON: ALLOWED_USER_IDS=[111,222].
#   Форма 111,222 падает с SettingsError.
#
# TODO (шаг 0): проверить, что TIMEZONE существует: ZoneInfo(...) на Windows требует tzdata.
# TODO (шаг 1): рабочая база сейчас лежит в корне (bot.db), а план ведёт в data/bot.db.
#   Она пуста, поэтому новую создаст раннер миграций. Старую не удаляй, пока он не заработает.
