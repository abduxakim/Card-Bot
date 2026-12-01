"""Подписки и напоминания (решение T7: кнопка «Оплачено / Пропустить»)."""

from datetime import date, datetime

from bot.db.database import Database
from bot.models import Subscription, SubscriptionDraft, SubscriptionDue


class SubscriptionService:
    def __init__(self, db: Database) -> None:
        self.db = db

    async def add(self, user_id: int, draft: SubscriptionDraft) -> int:
        """Создаёт подписку."""
        # TODO (шаг 11): для monthly и yearly взять billing_day из draft.next_date, у weekly None.
        # TODO (шаг 11): собрать NewSubscription, даты как строки ISO, вызвать insert.
        pass

    async def list_active(self, user_id: int) -> list[Subscription]:
        """[нет в плане] Список для экрана подписок."""
        # TODO (шаг 11): вызвать SubscriptionRepository.list_active.
        pass

    async def collect_reminders(self, today: date) -> list[SubscriptionDue]:
        """Собирает подписки для напоминания."""
        # TODO (шаг 11): вызвать list_due_for_reminder(today.isoformat()).
        pass

    async def mark_reminded(
        self, user_id: int, sub_id: int, for_date: date, today: date
    ) -> None:
        """[нет в плане] Планировщику нельзя идти в repository напрямую."""
        # TODO (шаг 11): вызвать set_last_reminded с датой платежа и сегодняшним днём,
        #   только после успешной отправки: иначе несостоявшееся напоминание сочтётся отправленным.
        pass

    async def mark_paid(
        self, user_id: int, sub_id: int, for_date: date, at: datetime
    ) -> int | None:
        """Создаёт расход и сдвигает дату. None, если кнопку уже нажимали."""
        # TODO (шаг 11): в транзакции получить подписку, посчитать next_payment().
        # TODO (шаг 11): сначала advance_payment. При False вернуть None без записи операции:
        #   это защита от двойного нажатия.
        # TODO (шаг 11): создать regular-операцию с subscription_id, вернуть её id.
        pass

    async def skip(self, user_id: int, sub_id: int, for_date: date) -> bool:
        """Сдвигает дату без расхода. False, если кнопку уже нажимали."""
        # TODO (шаг 11): тот же advance_payment, но без операции.
        pass

    async def disable(self, user_id: int, sub_id: int) -> None:
        """Выключает подписку: история операций не теряет связь с ней."""
        # TODO (шаг 11): set_active(False), при отсутствии записи NotFoundError.
        pass
