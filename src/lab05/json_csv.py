import csv
import json
from pathlib import Path


def json_to_csv(json_path: str, csv_path: str):
    """Преобразуем JSON в CSV."""
    source = Path(json_path)
    target = Path(csv_path)
    if source.suffix.lower() != ".json" or target.suffix.lower() != ".csv":
        raise ValueError("Ожидаются файлы с расширениями .json и .csv")

    with source.open(encoding="utf-8-sig") as file:
        data = json.load(file)

    if not isinstance(data, list) or not data or any(not isinstance(row, dict) for row in data):
        raise ValueError("Пустой JSON или неподдерживаемая структура")

    fieldnames = list(data[0])
    for row in data[1:]:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)
    if not fieldnames:
        raise ValueError("В JSON отсутствуют поля для CSV")

    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for row in data:
            writer.writerow({key: "" if row.get(key) is None else row.get(key, "") for key in fieldnames})


def csv_to_json(csv_path: str, json_path: str):
    """Преобразуем строки CSV в JSON."""
    source = Path(csv_path)
    target = Path(json_path)
    if source.suffix.lower() != ".csv" or target.suffix.lower() != ".json":
        raise ValueError("Ожидаются файлы с расширениями .csv и .json")

    with source.open(newline="", encoding="utf-8-sig") as file:
        sample = file.read()
        if not sample.strip():
            raise ValueError("Пустой CSV или отсутствует заголовок")
        file.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;")
        except csv.Error:
            dialect = csv.excel
        reader = csv.DictReader(file, dialect=dialect)
        if not reader.fieldnames or any(not name for name in reader.fieldnames):
            raise ValueError("CSV должен содержать заголовок")
        if len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError("Заголовки CSV не должны повторяться")
        rows = list(reader)
        if any(None in row or any(value is None for value in row.values()) for row in rows):
            raise ValueError("Строка CSV не соответствует заголовку")

    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as file:
        json.dump(rows, file, ensure_ascii=False, indent=2)
