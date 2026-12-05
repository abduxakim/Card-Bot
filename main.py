import asyncio
import logging

from aiogram import Bot, Dispatcher

from bot.config import Settings
from bot.handlers import router

# TODO (шаг 0): заменить print на logging. Импорт BOT_TOKEN и проверка токена
#   меняются вместе с config.py: Settings сам даст понятную ошибку при старте.
# TODO (шаг 1): при старте: Database(path), enable_wal(), apply_migrations(...).
# TODO (шаг 3): dp["services"] = build_services(...), dp["tz"] = tz.
#   Всё, что лежит в dp[...], aiogram передаёт в обработчики по имени аргумента.
# TODO (шаг 3): dp.update.outer_middleware(AuthMiddleware(...)), bot.set_my_commands(...).
# TODO (шаг 3): Dispatcher(events_isolation=SimpleEventIsolation()): защита от двойного нажатия.
# TODO (шаг 7): setup_scheduler(...).start() перед polling.
# TODO (шаг 12): setup_logging(...) и ThrottlingMiddleware.

settings = Settings()
logger = logging.getLogger(__name__)


async def main() -> None:
    if not settings.BOT_TOKEN.get_secret_value() or "put-your-token" in settings.BOT_TOKEN.get_secret_value():
        raise SystemExit("Укажите BOT_TOKEN в файле .env")
    bot = Bot(settings.BOT_TOKEN.get_secret_value())
    dp = Dispatcher()
    dp.include_router(router)
    logger.info("Hello World!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO,
                            format="%(asctime)s | %(levelname)s | %(message)s")
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot stopped by a admin")
    
    
   
