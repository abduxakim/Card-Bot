"""Изоляция пользователей: закрепляет правило «первый аргумент метода данных это user_id»."""

import pytest


def test_foreign_ids_are_invisible() -> None:
    # TODO (шаг 4): два пользователя на временной базе. Каждый метод с чужим id
    #   возвращает None, пустой список или False. Дополняй тест на каждом новом шаге.
    pytest.skip("TODO (шаг 4)")


def test_two_users_can_have_same_card_name() -> None:
    # TODO (шаг 4): у каждого своя «HUMO», а второй у того же владельца быть не может.
    pytest.skip("TODO (шаг 4)")
