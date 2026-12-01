"""Тесты разбора сумм.

Заглушки стоят через pytest.skip, а не pass: тест с pass был бы зелёным, ничего не проверяя.
Убирай skip, когда пишешь тест.
"""

import pytest


def test_parse_amount_valid() -> None:
    # TODO (шаг 2): 50000 -> 50000, «50 000» -> 50000, 50к -> 50000, 1.5м -> 1500000.
    pytest.skip("TODO (шаг 2)")


def test_parse_amount_rejects_bad_input() -> None:
    # TODO (шаг 2): 0, -5, abc, пустая строка и сумма выше 1 000 000 000 дают AmountError.
    #   Подсказка: with pytest.raises(AmountError).
    pytest.skip("TODO (шаг 2)")


def test_format_amount() -> None:
    # TODO (шаг 2): 1250000 -> «1 250 000 сум».
    pytest.skip("TODO (шаг 2)")
