import csv
from pathlib import Path

from openpyxl import Workbook


def csv_to_xlsx(csv_path: str, xlsx_path: str):
    """Переносим строки CSV на лист Sheet1 и подбираем ширину колонок."""
    source = Path(csv_path)
    target = Path(xlsx_path)
    if source.suffix.lower() != ".csv" or target.suffix.lower() != ".xlsx":
        raise ValueError("Ожидаются файлы с расширениями .csv и .xlsx")

    with source.open(newline="", encoding="utf-8-sig") as file:
        sample = file.read()
        if not sample.strip():
            raise ValueError("Пустой CSV или отсутствует заголовок")
        file.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;")
        except csv.Error:
            dialect = csv.excel
        rows = list(csv.reader(file, dialect=dialect))

    if not rows or not rows[0] or any(not cell for cell in rows[0]):
        raise ValueError("CSV должен содержать заголовок")
    if any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Строки CSV должны соответствовать заголовку")

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Sheet1"
    for row in rows:
        sheet.append(row)
    for column in sheet.columns:
        letter = column[0].column_letter
        width = max(len(str(cell.value or "")) for cell in column)
        sheet.column_dimensions[letter].width = max(8, width + 2)

    target.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(target)
