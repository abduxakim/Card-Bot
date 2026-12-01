"""Тесты дат: границы месяца, таймзона и следующая дата оплаты."""

import pytest


def test_month_bounds() -> None:
    # TODO (шаг 2): октябрь 2026 -> '2026-10-01 00:00:00' и '2026-11-01 00:00:00'.
    # TODO (шаг 2): декабрь должен дать начало января следующего года.
    pytest.skip("TODO (шаг 2)")


def test_to_db_month_boundary() -> None:
    # TODO (шаг 2): 1 ноября 00:30 в Ташкенте это 31 октября 19:30 по UTC.
    #   В базу должно попасть '2026-11-01 00:30:00', а не октябрь.
    # TODO (шаг 2): naive datetime должен быть отвергнут.
    pytest.skip("TODO (шаг 2)")


def test_next_payment() -> None:
    # TODO (шаг 2): значения уже проверены на схеме:
    #   date(2027, 1, 31), monthly, 31 -> date(2027, 2, 28)
    #   date(2027, 2, 28), monthly, 31 -> date(2027, 3, 31)
    #   date(2028, 2, 29), yearly, 29 -> date(2029, 2, 28)
    #   date(2031, 2, 28), yearly, 29 -> date(2032, 2, 29)
    pytest.skip("TODO (шаг 2)")
