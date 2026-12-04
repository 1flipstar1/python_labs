from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa) -> dict:
    """Собираем и проверяем запись студента."""
    rec = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(rec)
    rec["gpa"] = float(gpa)
    return rec


def validate_student(rec: dict) -> None:
    """Проверяем поля и значения записи."""
    if not isinstance(rec, dict):
        raise ValueError("Запись студента должна быть словарём")
    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError(f"Ожидаются ровно поля {', '.join(STUDENT_FIELDS)}")

    for field in ("fio", "group"):
        if not isinstance(rec[field], str) or not rec[field].strip():
            raise ValueError(f"Поле {field} должно быть непустой строкой")

    birthdate = rec["birthdate"]
    if not isinstance(birthdate, str):
        raise ValueError("Поле birthdate должно быть строкой в формате YYYY-MM-DD")
    try:
        birth = date.fromisoformat(birthdate)
    except ValueError as exc:
        raise ValueError("В поле birthdate ожидается существующая дата в формате YYYY-MM-DD") from exc
    if birth.isoformat() != birthdate:
        raise ValueError("Поле birthdate должно быть в формате YYYY-MM-DD")
    if birth > date.today():
        raise ValueError("Дата рождения не может быть в будущем")

    gpa = rec["gpa"]
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("Поле gpa должно быть числом")
    if not 0 <= gpa <= 5:
        raise ValueError("Поле gpa должно быть от 0 до 5")


def student_age(rec: dict, today: date | None = None) -> int:
    """Считаем полные годы на указанную дату."""
    validate_student(rec)
    birth = date.fromisoformat(rec["birthdate"])
    if today is None:
        today = date.today()

    age = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        age -= 1
    return age


def format_student(rec: dict) -> str:
    """Форматируем данные студента для вывода."""
    age = student_age(rec)
    surname, *names = rec["fio"].split()
    fio = surname
    if names:
        initials = "".join(f"{name[0].upper()}." for name in names)
        fio = f"{surname} {initials}"

    years = "лет"
    if not 11 <= age % 100 <= 14:
        if age % 10 == 1:
            years = "год"
        elif 2 <= age % 10 <= 4:
            years = "года"
    return f"{fio} ({rec['group']}), {age} {years}, GPA {rec['gpa']:.2f}"


def student_to_dict(rec: dict) -> dict:
    """Возвращаем копию записи для сериализации."""
    validate_student(rec)
    return rec.copy()


def student_from_dict(d: dict) -> dict:
    """Проверяем словарь и восстанавливаем запись."""
    validate_student(d)
    rec = {field: d[field] for field in STUDENT_FIELDS}
    rec["gpa"] = float(rec["gpa"])
    return rec


def update_student(rec: dict, **fields) -> dict:
    """Возвращаем новую запись с изменёнными полями."""
    updated = student_to_dict(rec)
    for field in fields:
        if field not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле {field}")
    updated.update(fields)
    return student_from_dict(updated)
