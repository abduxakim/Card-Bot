"""SQL таблицы subscriptions. Подписки не удаляют, а выключают: на них ссылаются операции."""

import aiosqlite

from bot.models import NewSubscription, Subscription, SubscriptionDue


class SubscriptionRepository:
    def __init__(self, conn: aiosqlite.Connection) -> None:
        self.conn = conn

    async def insert(self, user_id: int, draft: NewSubscription) -> int:
        """Добавляет подписку, возвращает её id."""
        # TODO (шаг 11): INSERT всех полей draft плюс user_id.
        pass

    async def get(self, user_id: int, sub_id: int) -> Subscription | None:
        """[нет в плане] Нужен mark_paid: сумма, категория и способ оплаты берутся из подписки."""
        # TODO (шаг 11): SELECT по паре user_id и id.
        pass

    async def list_active(self, user_id: int) -> list[Subscription]:
        """Подписки пользователя."""
        # TODO (шаг 11): SELECT с user_id и is_active = 1.
        pass

    async def list_due_for_reminder(self, today: str) -> list[SubscriptionDue]:
        """Все, кому пора напомнить. Единственный запрос без user_id: он нужен планировщику."""
        # TODO (шаг 11): JOIN users, чтобы получить telegram_id. Условия запроса:
        #   s.is_active = 1
        #   AND date(s.next_payment_date, '-' || s.reminder_days_before || ' days') <= :today
        #   AND (s.last_reminded_for IS NOT s.next_payment_date OR s.next_payment_date < :today)
        #   AND s.last_reminded_on IS NOT :today
        #   Последняя строка запрещает второе сообщение за день. IS NOT, а не <>:
        #   у новой подписки в колонке NULL, и с <> условие не сработало бы.
        pass

    async def set_last_reminded(
        self, user_id: int, sub_id: int, for_date: str, on_date: str
    ) -> None:
        """Отмечает отправку: for_date это дата платежа, on_date это сегодняшний день."""
        # TODO (шаг 11): UPDATE обеих колонок по паре user_id и id. В плане тип date,
        #   но в repository даты приходят строкой, поэтому здесь str.
        pass

    async def advance_payment(
        self, user_id: int, sub_id: int, expected: str, next_date: str
    ) -> bool:
        """Сдвигает дату оплаты. Защита от двойного нажатия: второй вызов вернёт False."""
        # TODO (шаг 11): UPDATE ... WHERE user_id = ? AND id = ?
        #   AND next_payment_date = ? AND is_active = 1, вернуть rowcount > 0.
        pass

    async def set_active(self, user_id: int, sub_id: int, active: bool) -> bool:
        """Включает или выключает подписку: замена удалению."""
        # TODO (шаг 11): UPDATE по паре user_id и id, вернуть rowcount > 0.
        pass
