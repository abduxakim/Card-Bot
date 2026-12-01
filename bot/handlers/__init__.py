from aiogram import Router

from . import start

router = Router()
router.include_router(start.router)

# TODO: подключать роутеры по мере готовности шага. Порядок здесь важен:
#   1. errors       глобальный обработчик ошибок (шаг 3)
#   2. start        команды и кнопки меню, раньше FSM (иначе «💸 Расход» попадёт в разбор суммы)
#   3. operations   шаг 4
#   4. history      шаг 6
#   5. debts        шаг 8
#   6. reports      шаг 9
#   7. subscriptions шаг 11
#   8. settings     шаг 12
#   9. fallback     всегда последним: ловит всё, что не нашло обработчика
# Импорт нового роутера потянет bot.services, поэтому пакеты шага 0 уже должны стоять.
