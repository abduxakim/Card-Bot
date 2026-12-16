"""Тесты разбора и форматирования сумм."""

import pytest

from bot.errors import AmountError
from bot.utils.money import MAX_AMOUNT, format_amount, parse_amount


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("50000", 50000),
        ("50 000", 50000),  # пробелы между разрядами
        (" 50000 ", 50000),  # случайные пробелы по краям
        ("50к", 50000),
        ("50К", 50000),  # регистр не важен
        ("1.5м", 1_500_000),  # дробь с суффиксом даёт целое
        ("1.25к", 1250),
        ("50.0", 50),  # дробная часть нулевая, тийинов нет
        ("1", 1),  # нижняя граница
        ("1000м", MAX_AMOUNT),  # верхняя граница
        # Неразрывный пробел: так выглядит сумма, скопированная из банковского приложения.
        ("50 000", 50000),
    ],
)
def test_parse_amount_valid(text: str, expected: int) -> None:
    result = parse_amount(text)
    assert result == expected
    # Деньги только int: float пролез бы сюда при умножении без Decimal.
    assert type(result) is int


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   ",
        "0",
        "-5",
        "abc",
        "к",  # суффикс без числа
        "50кк",
        "1.5",  # полтора сума: тийины не храним
        "1.2345к",  # 1234.5
        "1000000001",  # на 1 больше MAX_AMOUNT
        "1.5.5",
        ".5к",
        # Decimal сам по себе принял бы это как число, поэтому проверяем отдельно.
        "nan",
        "inf",
        "1e3",
        "1_000",
    ],
)
def test_parse_amount_rejects_bad_input(text: str) -> None:
    with pytest.raises(AmountError):
        parse_amount(text)


def test_parse_amount_rejects_none() -> None:
    # message.text равен None, если прислали фото или стикер вместо текста.
    with pytest.raises(AmountError):
        parse_amount(None)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (1_250_000, "1 250 000 сум"),
        (500, "500 сум"),  # меньше тысячи: без разделителей
        (1000, "1 000 сум"),
        (-5000, "-5 000 сум"),  # минус пригодится для баланса
    ],
)
def test_format_amount(value: int, expected: str) -> None:
    assert format_amount(value) == expected


def test_format_then_parse_roundtrip() -> None:
    # Что бот показал, то пользователь может прислать обратно, сумма та же.
    text = format_amount(1_250_000).removesuffix(" сум")
    assert parse_amount(text) == 1_250_000
