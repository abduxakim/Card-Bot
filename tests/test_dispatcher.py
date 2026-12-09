"""Проверяет, что tz из create_dispatcher доходит до обработчика по имени аргумента."""

from datetime import datetime
from zoneinfo import ZoneInfo

import pytest
from aiogram import Bot
from aiogram.types import Chat, Message, Update, User

from main import create_dispatcher


@pytest.mark.asyncio
async def test_tz_reaches_handler() -> None:
    tz = ZoneInfo("Asia/Tashkent")
    dp = create_dispatcher(tz)  # один вызов на все тесты: router нельзя подключить дважды
    assert dp["tz"] is tz   

    received = {}

    # Обработчик прямо на dp срабатывает раньше вложенных роутеров, поэтому fallback не помешает.
    async def capture(message: Message, tz: ZoneInfo) -> None:
        received["tz"] = tz
    
    dp.message.register(capture)

    # Поддельное сообщение: feed_update прогоняет его через aiogram без обращения к Telegram.
    user = User(id=1, is_bot=False, first_name="Test")
    message = Message(
        message_id=1,
        date=datetime.now(),
        chat=Chat(id=1, type="private"),
        from_user=user,
        text="ping",
    )
    bot = Bot("42:TEST")  # токен любой подходящего вида, запросов в сеть не будет
    await dp.feed_update(bot, Update(update_id=1, message=message))

    assert received["tz"] is tz
