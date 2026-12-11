"""Тесты дат: границы месяца, таймзона и следующая дата оплаты."""

from datetime import UTC, datetime
from zoneinfo import ZoneInfo

import pytest

from bot.utils.dates import to_db

TZ = ZoneInfo("Asia/Tashkent")


def test_month_bounds() -> None:
    # TODO (шаг 2): октябрь 2026 -> '2026-10-01 00:00:00' и '2026-11-01 00:00:00'.
    # TODO (шаг 2): декабрь должен дать начало января следующего года.
    pytest.skip("TODO (шаг 2)")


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


def test_next_payment() -> None:
    # TODO (шаг 2): значения уже проверены на схеме:
    #   date(2027, 1, 31), monthly, 31 -> date(2027, 2, 28)
    #   date(2027, 2, 28), monthly, 31 -> date(2027, 3, 31)
    #   date(2028, 2, 29), yearly, 29 -> date(2029, 2, 28)
    #   date(2031, 2, 28), yearly, 29 -> date(2032, 2, 29)
    pytest.skip("TODO (шаг 2)")
