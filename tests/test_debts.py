"""Тесты долгов на временной базе."""

import pytest


def test_partial_repayment_balance() -> None:
    # TODO (шаг 8): долг 100000, погашение 30000 -> остаток 70000, статус 'partial'.
    pytest.skip("TODO (шаг 8)")


def test_overpayment_rejected() -> None:
    # TODO (шаг 8): погашение больше остатка даёт DebtOverpaidError, операция не записана.
    pytest.skip("TODO (шаг 8)")


def test_cancel_with_repayments_rejected() -> None:
    # TODO (шаг 8): cancel при наличии погашений даёт DebtHasRepaymentsError.
    pytest.skip("TODO (шаг 8)")
