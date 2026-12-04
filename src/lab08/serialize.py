import csv
import json
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, student_to_dict


def students_to_json(students: list[dict], path: str | Path) -> None:
    """Записываем список студентов в JSON."""
    if not isinstance(students, list):
        raise TypeError("Ожидается список студентов")
    data = [student_to_dict(rec) for rec in students]

    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def students_from_json(path: str | Path) -> list[dict]:
    """Читаем и проверяем список студентов из JSON."""
    with Path(path).open(encoding="utf-8-sig") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Неверный JSON: строка {exc.lineno}, столбец {exc.colno}") from exc
    if not isinstance(data, list):
        raise ValueError("В JSON ожидается массив записей студентов")

    students = []
    for number, rec in enumerate(data, 1):
        try:
            students.append(student_from_dict(rec))
        except ValueError as exc:
            raise ValueError(f"Запись {number}: {exc}") from exc
    return students


def students_from_csv(path: str | Path) -> list[dict]:
    """Читаем и проверяем записи студентов из CSV."""
    students = []
    with Path(path).open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        fields = reader.fieldnames or []
        if len(fields) != len(STUDENT_FIELDS) or set(fields) != set(STUDENT_FIELDS):
            raise ValueError(f"Ожидается заголовок CSV с полями {', '.join(STUDENT_FIELDS)}")

        for number, rec in enumerate(reader, 1):
            if None in rec or None in rec.values():
                raise ValueError(f"Запись {number}: количество значений не соответствует заголовку CSV")
            try:
                rec["gpa"] = float(rec["gpa"])
            except ValueError as exc:
                raise ValueError(f"Запись {number}: поле gpa должно быть числом") from exc
            try:
                students.append(student_from_dict(rec))
            except ValueError as exc:
                raise ValueError(f"Запись {number}: {exc}") from exc
    return students
