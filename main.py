import asyncio
import logging
from zoneinfo import ZoneInfo

from aiogram import Bot, Dispatcher
from pydantic import ValidationError
from pydantic_settings import SettingsError

from bot.config import Settings
from bot.handlers import router

# TODO (шаг 1): при старте: Database(path), enable_wal(), apply_migrations(...).
# TODO (шаг 3): dp["services"] = build_services(...) в create_dispatcher.
# TODO (шаг 3): dp.update.outer_middleware(AuthMiddleware(...)), bot.set_my_commands(...).
# TODO (шаг 3): Dispatcher(events_isolation=SimpleEventIsolation()): защита от двойного нажатия.
# TODO (шаг 7): setup_scheduler(...).start() перед polling.
# TODO (шаг 12): setup_logging(...) и ThrottlingMiddleware.

logger = logging.getLogger(__name__)


def create_dispatcher(tz: ZoneInfo) -> Dispatcher:
    """Собирает Dispatcher без сети и без .env, поэтому его можно проверить в тестах."""
    dp = Dispatcher()
    dp["tz"] = tz  # попадёт в любой обработчик с аргументом tz: ZoneInfo
    # router подключается один раз за процесс, второй раз RuntimeError.
    dp.include_router(router)
    return dp


async def main() -> None:
    # Settings читается здесь, а не при импорте: тесты импортируют main.py без .env.
    try:
        settings = Settings()
    except ValidationError as exc:
        for error in exc.errors():
            # loc — кортеж вида ('BOT_TOKEN',), берём из него имя поля.
            field = error["loc"][0]
            # Убираем приставку pydantic, остаётся только наш текст из валидатора.
            message = error["msg"].removeprefix("Value error, ")
            logger.error("Ошибка в .env: %s: %s", field, message)
        raise SystemExit(1) from None
    except SettingsError as exc:
        logger.error("Ошибка в .env: %s", exc)
        raise SystemExit(1) from None  # Завершаем программу с кодом ошибки

    token = settings.BOT_TOKEN.get_secret_value()
    # TODO: проверка токена через Telegram API (bot.get_me()).

    bot = Bot(token)
    dp = create_dispatcher(ZoneInfo(settings.TIMEZONE))
    logger.info("Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бот остановлен")
