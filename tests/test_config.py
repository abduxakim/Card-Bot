"""Проверки Settings: валидаторы BOT_TOKEN и TIMEZONE."""

import pytest
from pydantic import ValidationError

from bot.config import Settings


def make_settings(**overrides) -> Settings:
    # _env_file=None: настоящий .env не читается, тест видит только то, что передали.
    fields = {"BOT_TOKEN": "123456:TEST", "ALLOWED_USER_IDS": [1], "ADMIN_ID": 1}
    fields.update(overrides)
    return Settings(_env_file=None, **fields)


def error_fields(exc: ValidationError) -> set[str]:
    # Имена полей, на которые пожаловался pydantic.
    return {err["loc"][0] for err in exc.errors()}


def test_valid_settings() -> None:
    settings = make_settings()
    assert settings.BOT_TOKEN.get_secret_value() == "123456:TEST"
    assert settings.TIMEZONE == "Asia/Tashkent"


@pytest.mark.parametrize("token", ["", "put-your-token-from-BotFather-here"])
def test_bot_token_rejects_empty_and_placeholder(token: str) -> None:
    # Заглушка берётся ровно из .env.example.
    with pytest.raises(ValidationError) as exc_info:
        make_settings(BOT_TOKEN=token)
    assert error_fields(exc_info.value) == {"BOT_TOKEN"}


@pytest.mark.parametrize("tz", ["Asia/Nowhere", "", "../etc"])
def test_timezone_rejects_bad_values(tz: str) -> None:
    with pytest.raises(ValidationError) as exc_info:
        make_settings(TIMEZONE=tz)
    assert error_fields(exc_info.value) == {"TIMEZONE"}


def test_all_errors_reported_together() -> None:
    # Pydantic собирает ошибки всех полей в одно исключение.
    with pytest.raises(ValidationError) as exc_info:
        make_settings(BOT_TOKEN="", TIMEZONE="Asia/Nowhere")
    assert error_fields(exc_info.value) == {"BOT_TOKEN", "TIMEZONE"}
