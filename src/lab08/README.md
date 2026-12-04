# Лабораторная работа 8

Модель Student без классов. Примеры запускаем из корня проекта.

## Задание A — модель Student

В [models.py](models.py) запись содержит ровно четыре ключа из `STUDENT_FIELDS`. Поля `fio` и `group` — непустые строки, `birthdate` — существующая дата в формате `YYYY-MM-DD` без будущих дат, `gpa` — число от 0 до 5. Значения `bool` отклоняются.

`make_student` собирает словарь, а `validate_student` проверяет ключи и значения. `student_age` считает полные годы, `format_student` выводит фамилию с инициалами, группу, возраст и балл. `student_to_dict` возвращает проверенную копию, `student_from_dict` восстанавливает запись и приводит GPA к `float`.

```python
from datetime import date

from src.lab08.models import make_student, student_age

student = make_student("Петрова Анна Сергеевна", "2007-09-20", "БИВТ-26-6-1", 5)
print(student_age(student, date(2026, 9, 19)))  # 18
print(student_age(student, date(2026, 9, 20)))  # 19
```

## Задание B — запись и чтение JSON

В [serialize.py](serialize.py) `students_to_json` сохраняет проверенные записи в JSON-массив, а `students_from_json` загружает их через `student_from_dict`. В режиме `strict` первая ошибочная запись вызывает `ValueError` с номером и причиной.

```python
from src.lab08.serialize import students_from_json, students_to_json

students = students_from_json("data/lab08/students_input.json")
path = "data/lab08/students_output.json"
students_to_json(students, path)
print(students_from_json(path) == students)  # True
```

Во [входном JSON](../../data/lab08/students_input.json) у второй записи `"gpa": 5`, в [выходном JSON](../../data/lab08/students_output.json) — `"gpa": 5.0`. Загрузка [students_bad.json](../../data/lab08/students_bad.json) останавливается на записи № 2 с датой `2003-02-30`.

## Задание со звёздочкой

`update_student` меняет копию записи. Неизвестный ключ вызывает `KeyError`, неверное значение — `ValueError`.

```python
from src.lab08.models import update_student

updated = update_student(student, gpa=4.8)
print(student["gpa"], updated["gpa"])  # 5.0 4.8
```

`students_from_csv` читает заголовок `fio,birthdate,group,gpa` через `csv.DictReader` и преобразует строку `gpa` вызовом `float()` перед валидацией.

## Результаты

На снимке показаны повторное чтение JSON, ошибка неверной даты и ошибка при `gpa=7`.

![Результаты запуска ЛР8](../../images/lab08/results.jpg)
