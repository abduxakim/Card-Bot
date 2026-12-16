"""Разбор и форматирование сумм. Деньги только int, float запрещён."""

import re
from decimal import Decimal

from bot.errors import AmountError

MIN_AMOUNT = 1
MAX_AMOUNT = 1_000_000_000


def parse_amount(text: str) -> int:
    """Разбирает сумму из текста или бросает AmountError.

    Должно приниматься: 50000, 50 000, 50к, 1.5м.
    """
    if text is None:
        raise AmountError("Amount text cannot be None")

    # split() без аргументов режет по любым пробелам, включая неразрывный   из банков.
    normalized = "".join(text.split()).lower()
    if normalized == "":
        raise AmountError("Amount text cannot be empty")
    multipliers = {
        "к": Decimal(1000),
        "м": Decimal(1000000),
    }
    has_suffix = normalized.endswith(("к", "м"))
    amount_part = normalized[:-1] if has_suffix else normalized
    multiplier = multipliers[normalized[-1]] if has_suffix else Decimal(1)

    if not re.fullmatch(r"\d+(\.\d+)?", amount_part):
        raise AmountError(f"Invalid amount format: {text}")

    amount = Decimal(amount_part) * multiplier

    if amount != amount.to_integral_value():
        raise AmountError(f"Fractional or invalid amount is not allowed: {text}")

    if amount < MIN_AMOUNT or amount > MAX_AMOUNT:
        raise AmountError(f"Amount out of range: {amount}")

    return int(amount)


def format_amount(value: int) -> str:
    """Форматирует сумму: 1250000 -> '1 250 000 сум'."""
    return f"{value:,}".replace(",", " ") + " сум"
