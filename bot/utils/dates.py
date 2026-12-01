"""Таймзона, формат дат для базы, границы месяца и следующая дата оплаты.

Формат базы: 'YYYY-MM-DD HH:MM:SS' в таймзоне из конфига. CHECK в схеме отвергает
isoformat() с буквой T и смещением, поэтому преобразование живёт только в to_db().
"""

from datetime import date, datetime
from zoneinfo import ZoneInfo


def now_local(tz: ZoneInfo) -> datetime:
    """Текущее время в таймзоне из конфига."""
    # TODO (шаг 2): datetime.now(tz). На Windows без пакета tzdata ZoneInfo падает.
    pass


def to_db(dt: datetime) -> str:
    """Единственное место преобразования datetime в строку для базы."""
    # TODO (шаг 2): dt.strftime("%Y-%m-%d %H:%M:%S").
    # TODO (шаг 2): РЕШИТЬ: message.date в aiogram приходит в UTC, а простой strftime запишет
    #   19:00 UTC как местное время вместо 00:00 в Ташкенте. Операции с 00:00 до 05:00 попадут
    #   на вчера, а в первую ночь месяца в прошлый месяц.
    #   Нужно привести к таймзоне из конфига и отвергать naive datetime.
    #   Для этого сигнатуре понадобится tz: подумай, как его передавать.
    pass


def month_bounds(year: int, month: int) -> tuple[str, str]:
    """Границы месяца для условий >= и <: начало месяца и начало следующего."""
    # TODO (шаг 2): для октября 2026 вернуть '2026-10-01 00:00:00' и '2026-11-01 00:00:00'.
    # TODO (шаг 2): не забыть переход декабрь -> январь следующего года.
    pass


def next_payment(current: date, interval: str, billing_day: int | None) -> date:
    """Следующая дата оплаты подписки."""
    # TODO (шаг 2): weekly: плюс 7 дней.
    # TODO (шаг 2): monthly и yearly: сдвинуть месяц, день взять как
    #   min(billing_day, дней в месяце). Подсказка: calendar.monthrange.
    #   Так подписка не съезжает: 31 янв -> 28 фев -> 31 мар.
    pass


# TODO (шаг 5): разбор даты, введённой пользователем, для кнопки «📅 Другая дата».
#   При ошибке бросать DateInputError.
