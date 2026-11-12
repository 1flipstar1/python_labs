# Лабораторная работа 6

Команды запускаем из корня проекта. Используем `argparse`, стандартную библиотеку и функции из предыдущих лабораторных. Текстовые файлы читаем в UTF-8.

## Задание A — вывод файла и частоты слов

Команда `cat` выводит файл построчно, флаг `-n` добавляет номера строк. Команда `stats` считает частоты функциями из ЛР3: приводит слова к нижнему регистру, заменяет `ё` на `е` и сортирует по частоте, при равенстве — по алфавиту.

Решение: [cli_text.py](cli_text.py).

| Команда | Параметры |
|---|---|
| `cat` | `--input` — путь к файлу, `-n` — нумерация строк |
| `stats` | `--input` — путь к тексту, `--top` — количество слов (по умолчанию 5) |

Параметр `--input` обязателен для обеих команд.

```text
python -m src.lab06.cli_text cat --input data/samples/people.csv -n
python -m src.lab06.cli_text stats --input data/samples/people.txt --top 5
```

Результат `stats`:

```text
Всего слов: 15
Уникальных слов: 10
Топ-5:
python:3
alice:2
bob:2
любит:2
в:1
```

![Вывод cat и stats в терминале](../../images/lab06/text.png)

## Задание B — конвертеры

Вызываем функции из ЛР5. У каждой команды обязательны `--in` (исходный файл) и `--out` (результат). Недостающие каталоги создаются автоматически.

Решение: [cli_convert.py](cli_convert.py).

| Команда | Преобразование |
|---|---|
| `json2csv` | Список словарей JSON → CSV с заголовком |
| `csv2json` | CSV → список словарей JSON, значения остаются строками |
| `csv2xlsx` | CSV → XLSX, лист `Sheet1` с подбором ширины столбцов |

```text
python -m src.lab06.cli_convert json2csv --in data/samples/people.json --out data/out/people.csv
python -m src.lab06.cli_convert csv2json --in data/samples/people.csv --out data/out/people.json
python -m src.lab06.cli_convert csv2xlsx --in data/samples/people.csv --out data/out/people.xlsx
```

```text
Готово: data/out/people.csv
Готово: data/out/people.json
Готово: data/out/people.xlsx
```

В результатах пять записей с полями `name`, `age`, `city`: [people.csv](../../data/out/people.csv), [people.json](../../data/out/people.json), [people.xlsx](../../data/out/people.xlsx). XLSX создаём средствами стандартной библиотеки, без внешних пакетов.

![Запуск конвертеров в терминале](../../images/lab06/convert.png)

## Справка и ошибки

Параметр `--help` выводит справку программы или выбранной подкоманды:

```text
python -m src.lab06.cli_text --help
python -m src.lab06.cli_text cat --help
python -m src.lab06.cli_text stats --help
python -m src.lab06.cli_convert --help
python -m src.lab06.cli_convert json2csv --help
python -m src.lab06.cli_convert csv2json --help
python -m src.lab06.cli_convert csv2xlsx --help
```

При отсутствии файла возникает `FileNotFoundError`. Неверные аргументы и ошибки формата выводим через `parser.error(...)` с кодом завершения 2. При преобразовании CSV в JSON повторяющиеся заголовки отклоняем, чтобы не потерять значения.

```text
python -m src.lab06.cli_text stats --input data/samples/people.txt --top -1
```

Результат: `error: Количество слов не может быть отрицательным`.

![Справка в терминале](../../images/lab06/help.png)

![Ошибки в терминале](../../images/lab06/errors.png)
