"""Фоновые задачи: напоминания и бэкап."""

from aiogram import Bot

from bot.services import Services


async def send_subscription_reminders(bot: Bot, services: Services) -> None:
    """Рассылает напоминания, не чаще одного сообщения на подписку в день."""
    # TODO (шаг 11): получить список из services.subscriptions.collect_reminders(today).
    # TODO (шаг 11): отправить каждому сообщение на telegram_id с sub_reminder_kb.
    # TODO (шаг 11): после успешной отправки вызвать mark_reminded.
    # TODO (шаг 11): ловить ошибку отправки на каждой подписке: сбой у одного
    #   пользователя не должен останавливать рассылку остальным.
    pass


async def run_backup(bot: Bot, services: Services, admin_id: int) -> None:
    """Делает бэкап и отправляет файл администратору."""
    # TODO (шаг 7): services.backup.create(), затем prune().
    # TODO (шаг 7): файл отправлять только admin_id: в нём данные всех пользователей.
    # TODO (шаг 7): проверить восстановление: открыть копию в DBeaver.
    pass
