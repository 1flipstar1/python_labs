import argparse
from pathlib import Path

from src.lib.text import normalize, tokenize, count_freq, top_n


def main():
    """Выводим файл или считаем частоты слов."""
    parser = argparse.ArgumentParser(description="Работа с текстом")
    sub = parser.add_subparsers(dest="cmd", required=True)

    # Команда для вывода строк
    p1 = sub.add_parser("cat", help="Вывести содержимое файла")
    p1.add_argument("--input", required=True, help="Путь к файлу UTF-8")
    p1.add_argument("-n", action="store_true", help="Показать номера строк")

    # Команда для подсчёта слов
    p2 = sub.add_parser("stats", help="Посчитать частоты слов")
    p2.add_argument("--input", required=True, help="Путь к тексту UTF-8")
    p2.add_argument("--top", type=int, default=5, help="Количество слов, по умолчанию 5")
    args = parser.parse_args()

    if args.cmd == "stats" and args.top < 0:
        parser.error("Количество слов не может быть отрицательным")

    p = Path(args.input)
    if not p.exists():
        raise FileNotFoundError(f"Файл не найден: {p}")

    try:
        if args.cmd == "cat":
            with p.open(encoding="utf-8-sig") as file:
                for i, line in enumerate(file, 1):
                    if args.n:
                        print(f"{i}: ", end="")
                    print(line, end="")  # Перенос строки уже есть в файле
        elif args.cmd == "stats":
            text = p.read_text(encoding="utf-8-sig")
            words = tokenize(normalize(text))  # Функции из ЛР3
            freq = count_freq(words)
            print(f"Всего слов: {len(words)}")
            print(f"Уникальных слов: {len(freq)}")
            print(f"Топ-{args.top}:")
            for word, n in top_n(freq, args.top):
                print(f"{word}:{n}")
    except (OSError, ValueError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
