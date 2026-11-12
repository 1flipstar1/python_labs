import csv
from pathlib import Path

from xml.sax.saxutils import escape
from zipfile import ZipFile, ZIP_DEFLATED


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

    # XLSX — архив с XML-файлами. Собираем один лист без внешних библиотек.
    ns = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    cols = ""
    for i in range(len(rows[0])):
        width = max(8, max(len(row[i]) for row in rows) + 2)
        cols += f'<col min="{i + 1}" max="{i + 1}" width="{width}" customWidth="1"/>'

    data = ""
    for i, row in enumerate(rows, 1):
        data += f'<row r="{i}">'
        for value in row:
            # Значения CSV остаются строками, пробелы сохраняются
            data += '<c t="inlineStr"><is><t xml:space="preserve">'
            data += escape(value) + '</t></is></c>'
        data += '</row>'

    sheet = f'<worksheet xmlns="{ns}"><cols>{cols}</cols><sheetData>{data}</sheetData></worksheet>'
    book = f'<workbook xmlns="{ns}" xmlns:r="{rel}">'
    book += '<sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>'
    types = '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    types += '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    types += '<Default Extension="xml" ContentType="application/xml"/>'
    types += '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
    types += '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>'
    links = '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    target.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(target, "w", ZIP_DEFLATED) as file:
        file.writestr("[Content_Types].xml", types)
        file.writestr("_rels/.rels", links + f'<Relationship Id="rId1" Type="{rel}/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        file.writestr("xl/workbook.xml", book)
        file.writestr("xl/_rels/workbook.xml.rels", links + f'<Relationship Id="rId1" Type="{rel}/worksheet" Target="worksheets/sheet1.xml"/></Relationships>')
        file.writestr("xl/worksheets/sheet1.xml", sheet)
