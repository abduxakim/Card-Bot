"""Устаревшие кнопки и непонятные сообщения. Этот роутер подключается последним."""

from aiogram import Router
from aiogram.types import CallbackQuery, Message

router = Router(name="fallback")


async def on_stale_callback(callback: CallbackQuery) -> None:
    """Кнопка из завершённого сценария или до рестарта бота."""
    # TODO (шаг 4): callback.answer(texts.STALE_BUTTON, show_alert=True).
    #   Сюда же попадёт второе нажатие «Сохранить»: FSM уже очищен.
    pass


async def on_unknown_text(message: Message) -> None:
    """Текст, который никто не обработал."""
    # TODO (шаг 4): короткая подсказка и главное меню.
    pass
