"""Иерархия ошибок проекта.

Сервисы бросают эти ошибки, handlers ловят их и показывают понятный текст из texts.py.
Всё, что не BotError, считается сбоем: его ловит handlers/errors.py.
"""


class BotError(Exception):
    """Базовая ошибка: её можно объяснить пользователю словами."""


class AmountError(BotError):
    """Сумму нельзя разобрать, или она вне диапазона 1 ... 1 000 000 000."""


class DateInputError(BotError):
    """Дату, введённую пользователем, нельзя разобрать."""


class NotFoundError(BotError):
    """Записи нет. Чужая запись неотличима от несуществующей, и это нарочно."""


class WrongCategoryTypeError(BotError):
    """Тип категории не подходит: доход с категорией расхода, обязательный доход."""


class DuplicateNameError(BotError):
    """Такое имя уже есть. Сравнение через casefold() в сервисе: COLLATE NOCASE не знает кириллицу."""


class DebtOverpaidError(BotError):
    """Погашение больше остатка."""

    # TODO (шаг 8): хранить остаток в ошибке, чтобы handler показал
    # «Остаток по долгу 30 000 сум». Подсказка: свой __init__(self, remaining: int).


class DebtHasRepaymentsError(BotError):
    """Долг нельзя отменить, пока в истории есть его погашения."""


class DebtIssueDeleteError(BotError):
    """Операцию выдачи долга нельзя удалить из истории: отмена идёт через карточку долга."""
