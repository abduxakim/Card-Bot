"""Таймзона, формат дат для базы, границы месяца и следующая дата оплаты.

Формат базы: 'YYYY-MM-DD HH:MM:SS' в таймзоне из конфига. CHECK в схеме отвергает
isoformat() с буквой T и смещением, поэтому преобразование живёт только в to_db().
"""

import calendar
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

# Единый формат времени в базе. Должен совпадать с CHECK для created_at в schema.sql.
DB_FORMAT = "%Y-%m-%d %H:%M:%S"


def now_local(tz: ZoneInfo) -> datetime:
    """Текущее время в таймзоне из конфига."""
    return datetime.now(tz)


def to_db(dt: datetime, tz: ZoneInfo) -> str:
    """Единственное место преобразования datetime в строку для базы."""
    # Время без зоны (naive) отвергаем: непонятно, UTC это или Ташкент.
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError("Naive datetime is not allowed")
    # message.date приходит в UTC: сначала переводим в tz, потом в формат базы.
    return dt.astimezone(tz).strftime(DB_FORMAT)


def shift_month(year: int, month: int, delta: int) -> tuple[int, int]:
    """Сдвигает (год, месяц) на delta месяцев: (2026, 12, +1) -> (2027, 1). [нет в плане]"""
    if not (1 <= month <= 12):
        raise ValueError(f"Invalid month: {month}")
    # Дата одним числом: месяцы от нулевого года, январь = 0. Так декабрь не особый случай.
    total_months = year * 12 + (month - 1) + delta
    # Раскладываем обратно. % 12 даёт 0..11 даже для минуса, поэтому месяц всегда 1..12.
    # Год вне 1..9999 проверять не нужно: datetime и date сами бросят ValueError.
    new_year = total_months // 12
    new_month = total_months % 12 + 1
    return new_year, new_month


def month_bounds(year: int, month: int) -> tuple[str, str]:
    """Границы месяца для условий >= и <: начало месяца и начало следующего."""
    # Конец = начало следующего месяца, условие < не захватит его первую секунду.
    next_year, next_month = shift_month(year, month, 1)
    date_start = datetime(year, month, 1).strftime(DB_FORMAT)
    date_end = datetime(next_year, next_month, 1).strftime(DB_FORMAT)
    return date_start, date_end


def next_payment(current: date, interval: str, billing_day: int | None) -> date:
    """Следующая дата оплаты подписки."""
    
    weekly = timedelta(weeks=1)
    if interval == "weekly":
        return current + weekly
    elif billing_day is None:
        raise ValueError("billing_day must be provided for monthly or yearly intervals")
    elif interval == "monthly":
        # monthly = (год, месяц) следующего месяца.
        monthly = shift_month(current.year, current.month, 1)
        # monthrange возвращает (день недели 1-го числа, дней в месяце), нужно второе.
        _, amount_of_days_in_month = calendar.monthrange(monthly[0], monthly[1])
        # День берём из billing_day, а не из current: так 31 янв -> 28 фев -> 31 мар.
        payment_day = min(billing_day, amount_of_days_in_month)
        return date(monthly[0], monthly[1], payment_day)
    elif interval == "yearly":
        # То же самое, только сдвиг на 12 месяцев: 29 фев 2028 -> 28 фев 2029.
        yearly = shift_month(current.year, current.month, 12)
        _, amount_of_days_in_month = calendar.monthrange(yearly[0], yearly[1])
        payment_day = min(billing_day, amount_of_days_in_month)
        return date(yearly[0], yearly[1], payment_day)
    else:
        raise ValueError(f"Invalid billing interval: {interval}")


# TODO (шаг 5): разбор даты, введённой пользователем, для кнопки «📅 Другая дата».
#   При ошибке бросать DateInputError.
