"""Создание планировщика и регистрация задач."""

from zoneinfo import ZoneInfo

from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from bot.services import Services


def setup_scheduler(
    bot: Bot, services: Services, tz: ZoneInfo, admin_id: int
) -> AsyncIOScheduler:
    """Регистрирует задачи и возвращает планировщик. Запуск делает main.py.

    admin_id [нет в плане]: без него нельзя зарегистрировать run_backup.
    """
    # TODO (шаг 7): создать AsyncIOScheduler(timezone=tz).
    # TODO (шаг 7): добавить run_backup раз в сутки.
    # TODO (шаг 11): добавить send_subscription_reminders раз в сутки.
    # TODO (шаг 11): догнать пропущенное при старте: ПК мог быть выключен в момент запуска.
    pass
