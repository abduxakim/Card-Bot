"""Тесты дат: границы месяца, таймзона и следующая дата оплаты."""

from datetime import UTC, date, datetime, timedelta
from zoneinfo import ZoneInfo

import pytest

from bot.utils.dates import month_bounds, next_payment, now_local, shift_month, to_db

TZ = ZoneInfo("Asia/Tashkent")


@pytest.mark.parametrize(
    ("year", "month", "delta", "expected"),
    [
        (2026, 10, 1, (2026, 11)),  # обычный шаг вперёд
        (2026, 12, 1, (2027, 1)),  # через декабрь: меняется год
        (2026, 1, -1, (2025, 12)),  # назад через январь (кнопка «← месяц» в отчётах)
        (2026, 3, 12, (2027, 3)),  # ровно год вперёд (yearly-подписка)
        (2026, 11, 14, (2028, 1)),  # больше года за раз
        (2026, 1, -13, (2024, 12)),  # больше года назад
        (2026, 5, 0, (2026, 5)),  # нулевой сдвиг ничего не меняет
    ],
)
def test_shift_month(
    year: int, month: int, delta: int, expected: tuple[int, int]
) -> None:
    assert shift_month(year, month, delta) == expected


def test_now_local_is_aware_and_current() -> None:
    result = now_local(TZ)
    # Время с зоной, иначе to_db его отвергнет.
    assert result.tzinfo is TZ
    # Это тот же момент, что и сейчас: разница с UTC-часами меньше секунды.
    assert abs(result - datetime.now(UTC)) < timedelta(seconds=1)


def test_month_bounds() -> None:
    assert month_bounds(2026, 10) == ("2026-10-01 00:00:00", "2026-11-01 00:00:00")


def test_month_bounds_december_goes_to_next_year() -> None:
    assert month_bounds(2026, 12) == ("2026-12-01 00:00:00", "2027-01-01 00:00:00")


def test_month_bounds_chain_without_gaps() -> None:
    # Конец каждого месяца совпадает с началом следующего: ни одна запись не теряется.
    for month in range(1, 12):
        assert month_bounds(2026, month)[1] == month_bounds(2026, month + 1)[0]


def test_month_bounds_same_format_as_to_db() -> None:
    # Отчёт сравнивает строки из базы со строками границ: формат обязан совпадать.
    start, _ = month_bounds(2026, 10)
    assert start == to_db(datetime(2026, 10, 1, tzinfo=TZ), TZ)


@pytest.mark.parametrize("month", [0, 13, -1])
def test_month_bounds_rejects_bad_month(month: int) -> None:
    with pytest.raises(ValueError):
        month_bounds(2026, month)


def test_to_db_month_boundary() -> None:
    # Так время приходит из Telegram (message.date в UTC): 1 ноября 00:30 в Ташкенте.
    utc_time = datetime(2026, 10, 31, 19, 30, tzinfo=UTC)
    assert to_db(utc_time, TZ) == "2026-11-01 00:30:00"


def test_to_db_keeps_local_time() -> None:
    # Время уже в Ташкенте (так вернёт now_local): меняется только формат.
    local_time = datetime(2026, 11, 1, 0, 30, 5, tzinfo=TZ)
    assert to_db(local_time, TZ) == "2026-11-01 00:30:05"


def test_to_db_rejects_naive() -> None:
    # Без tzinfo непонятно, чьё это время, поэтому to_db должна отказаться.
    with pytest.raises(ValueError):
        to_db(datetime(2026, 11, 1, 0, 30), TZ)


@pytest.mark.parametrize(
    ("current", "interval", "billing_day", "expected"),
    [
        # weekly: billing_day всегда None, так требует CHECK в schema.sql.
        (date(2026, 12, 14), "weekly", None, date(2026, 12, 21)),
        (date(2026, 12, 28), "weekly", None, date(2027, 1, 4)),  # через Новый год
        (date(2026, 12, 15), "monthly", 15, date(2027, 1, 15)),  # через декабрь
        # 31-е в коротком месяце прижимается к концу, потом возвращается обратно.
        (date(2027, 1, 31), "monthly", 31, date(2027, 2, 28)),
        (date(2027, 2, 28), "monthly", 31, date(2027, 3, 31)),
        # 29 февраля: в обычный год 28-е, в високосный снова 29-е.
        (date(2028, 2, 29), "yearly", 29, date(2029, 2, 28)),
        (date(2031, 2, 28), "yearly", 29, date(2032, 2, 29)),
    ],
)
def test_next_payment(
    current: date, interval: str, billing_day: int | None, expected: date
) -> None:
    assert next_payment(current, interval, billing_day) == expected


def test_next_payment_rejects_unknown_interval() -> None:
    with pytest.raises(ValueError):
        next_payment(date(2026, 12, 14), "daily", 14)


def test_next_payment_monthly_needs_billing_day() -> None:
    # Без дня списания непонятно, на какое число ставить monthly.
    with pytest.raises(ValueError):
        next_payment(date(2026, 12, 14), "monthly", None)
