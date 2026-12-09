"""Таймзона, формат дат для базы, границы месяца и следующая дата оплаты.

Формат базы: 'YYYY-MM-DD HH:MM:SS' в таймзоне из конфига. CHECK в схеме отвергает
isoformat() с буквой T и смещением, поэтому преобразование живёт только в to_db().
"""

from datetime import date, datetime
from zoneinfo import ZoneInfo


def now_local(tz: ZoneInfo) -> datetime:
    """Текущее время в таймзоне из конфига."""
    # TODO (шаг 2): datetime.now(tz). На Windows без пакета tzdata ZoneInfo падает.


def to_db(dt: datetime, tz: ZoneInfo) -> str:
    """Единственное место преобразования datetime в строку для базы."""
    # Время без зоны (naive) отвергаем: непонятно, UTC это или Ташкент.
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError("Naive datetime is not allowed")
    # message.date приходит в UTC: сначала переводим в tz, потом в формат базы.
    return dt.astimezone(tz).strftime("%Y-%m-%d %H:%M:%S")


def month_bounds(year: int, month: int) -> tuple[str, str]:
    """Границы месяца для условий >= и <: начало месяца и начало следующего."""
    # TODO (шаг 2): для октября 2026 вернуть '2026-10-01 00:00:00' и '2026-11-01 00:00:00'.
    # TODO (шаг 2): не забыть переход декабрь -> январь следующего года.


def next_payment(current: date, interval: str, billing_day: int | None) -> date:
    """Следующая дата оплаты подписки."""
    # TODO (шаг 2): weekly: плюс 7 дней.
    # TODO (шаг 2): monthly и yearly: сдвинуть месяц, день взять как
    #   min(billing_day, дней в месяце). Подсказка: calendar.monthrange.
    #   Так подписка не съезжает: 31 янв -> 28 фев -> 31 мар.


# TODO (шаг 5): разбор даты, введённой пользователем, для кнопки «📅 Другая дата».
#   При ошибке бросать DateInputError.
