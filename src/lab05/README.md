# Лабораторная работа 5

## Задание A — JSON ↔ CSV

Загружаем список словарей из JSON и формируем CSV. Колонки идут в порядке ключей первого объекта, затем добавляются новые ключи в порядке появления; отсутствующие значения оставляем пустыми. При обратном преобразовании значения CSV сохраняем строками. Разделитель CSV определяем по содержимому (запятая или точка с запятой).

Решение: [json_csv.py](json_csv.py).

```python
from src.lab05.json_csv import csv_to_json, json_to_csv

json_to_csv("data/samples/people.json", "data/out/people_from_json.csv")
csv_to_json("data/samples/people.csv", "data/out/people_from_csv.json")
```

В обоих результатах пять записей с полями `name`, `age`, `city`. Значения в JSON после обратного преобразования остаются строками.

## Задание B — CSV → XLSX

Читаем заголовок и строки CSV, записываем их на лист `Sheet1`. Ширину каждого столбца устанавливаем по самому длинному значению с запасом в два символа, минимум — 8.

Решение: [csv_xlsx.py](csv_xlsx.py).

```python
from src.lab05.csv_xlsx import csv_to_xlsx

csv_to_xlsx("data/samples/cities.csv", "data/out/people.xlsx")
```

Запуск из корня проекта:

```text
python -c "from src.lab05.csv_xlsx import csv_to_xlsx; csv_to_xlsx('data/samples/cities.csv', 'data/out/people.xlsx')"
```

XLSX собираем через `zipfile` и XML из стандартной библиотеки, без внешних пакетов.

Все файлы читаем и записываем в UTF-8. CSV поддерживает разделители `,` и `;`, пути указываем относительно корня проекта. Если исходного файла нет, возникает `FileNotFoundError`; при неподходящем расширении, пустом содержимом или неверной структуре — `ValueError`.

## Набор данных и примеры

Для каждого сценария используем входной файл из `data/samples/`, а результат сохраняем в `data/out/`. Команды запускаем из корня проекта.

### 1. JSON → CSV

Преобразуем `people.json` и проверяем заголовок и количество строк. Ожидаем колонки `name,age,city` и пять строк с данными.

```text
python -c "from src.lab05.json_csv import json_to_csv; json_to_csv('data/samples/people.json', 'data/out/people_from_json.csv')"
```

Результат: [people_from_json.csv](../../data/out/people_from_json.csv).

### 2. CSV → JSON

Преобразуем `people.csv`. Сравниваем ключи первой записи и количество объектов с исходными данными: ожидаем `name`, `age`, `city` и пять объектов. Значения сохраняются строками.

```text
python -c "from src.lab05.json_csv import csv_to_json; csv_to_json('data/samples/people.csv', 'data/out/people_from_csv.json')"
```

Результат: [people_from_csv.json](../../data/out/people_from_csv.json).

### 3. CSV → XLSX

Преобразуем `cities.csv`, затем открываем книгу в Excel или LibreOffice. Проверяем лист `Sheet1`, заголовок, пять записей и ширину каждого столбца. Получилось шесть строк; ширины столбцов — 15, 9 и 12 символов.

```text
python -c "from src.lab05.csv_xlsx import csv_to_xlsx; csv_to_xlsx('data/samples/cities.csv', 'data/out/people.xlsx')"
```

Результат: [people.xlsx](../../data/out/people.xlsx).

В этой сессии не удалось сохранить снимки экрана: инструмент захвата не обнаружил доступных окон или браузеров. Выходные файлы созданы конвертерами и доступны по ссылкам выше.

## Дополнительные примеры

Исходные примеры `people.json`, `people.csv` и `cities.csv` оставляем без изменений. Для каждого сценария подготовили отдельный набор данных:

| Сценарий | Новый входной файл | Результат |
|---|---|---|
| JSON → CSV | [employees.json](../../data/samples/employees.json) | [employees_from_json.csv](../../data/out/employees_from_json.csv) — заголовок `employee,department,level,office`, 3 строки данных |
| CSV → JSON | [library.csv](../../data/samples/library.csv) | [library_from_csv.json](../../data/out/library_from_csv.json) — ключи `book_id`, `title`, `available`, 3 объекта |
| CSV → XLSX | [stations.csv](../../data/samples/stations.csv) | [stations.xlsx](../../data/out/stations.xlsx) — лист `Sheet1`, 4 строки, ширины колонок 9, 9 и 10 |

Запускаем три конвертации из корня проекта:

```python
from src.lab05.csv_xlsx import csv_to_xlsx
from src.lab05.json_csv import csv_to_json, json_to_csv

json_to_csv("data/samples/employees.json", "data/out/employees_from_json.csv")
csv_to_json("data/samples/library.csv", "data/out/library_from_csv.json")
csv_to_xlsx("data/samples/stations.csv", "data/out/stations.xlsx")
```

