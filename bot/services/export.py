"""Сборка Excel на XlsxWriter (решение T4). Отчёт только записывается, читать файл не нужно."""

from bot.models import MonthlyReport, Transaction


class ExportService:
    def monthly_xlsx(self, report: MonthlyReport, rows: list[Transaction]) -> bytes:
        """Собирает файл в памяти.

        Метод обычный, не async, и блокирует поток. Вызывать через asyncio.to_thread.
        """
        # TODO (шаг 10): создать книгу в io.BytesIO:
        #   Workbook(buf, {"in_memory": True, "strings_to_formulas": False}).
        #   Второй параметр закрывает инъекцию формул: «=1+1» запишется как строка.
        # TODO (шаг 10): лист сводки и лист операций, вернуть buf.getvalue().
        pass
