import argparse
import sys

from src.lab08.models import format_student
from src.lab09.group import (
    add_student,
    find_students,
    list_students,
    remove_student,
    update_student,
)

DEFAULT_DB = "data/lab09/students.csv"


def make_parser() -> argparse.ArgumentParser:
    """Функция настраивает разбор команд и параметров

    Поддерживает команды add, list, find, remove и update. Параметр --db
    можно указать до или после подкоманды.

    Вывод:
        Объект ArgumentParser с настроенными командами и параметрами
    """

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--db", default=argparse.SUPPRESS, help="Путь к CSV-файлу")

    parser = argparse.ArgumentParser(description="Список студентов", parents=[common])
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", parents=[common], help="Добавить студента")
    add.add_argument("--fio", required=True)
    add.add_argument("--birthdate", required=True)
    add.add_argument("--group", required=True)
    add.add_argument("--gpa", required=True)

    listing = commands.add_parser("list", parents=[common], help="Показать список")
    listing.add_argument("--sort", choices=("fio", "gpa"))

    find = commands.add_parser("find", parents=[common], help="Найти по части ФИО")
    find.add_argument("--q", required=True)

    remove = commands.add_parser("remove", parents=[common], help="Удалить по ФИО")
    remove.add_argument("--fio", required=True)

    update = commands.add_parser("update", parents=[common], help="Обновить данные")
    update.add_argument("--fio", required=True)
    update.add_argument("--gpa")
    update.add_argument("--group")
    update.add_argument("--birthdate")
    return parser


def parse_gpa(value: str) -> float:
    """Функция преобразует средний балл из строки в число

    Аргументы:
        value: строка со средним баллом из командной строки

    Вывод:
        Средний балл как число типа float

    Ошибки:
        ValueError: если строку нельзя преобразовать в число
    """

    try:
        return float(value)
    except ValueError:
        raise ValueError("Средний балл должен быть числом")


def main(argv: list[str] | None = None) -> int:
    """Функция выполняет выбранную подкоманду и печатает результат

    Аргументы:
        argv: список аргументов (по умолчанию берётся из командной строки)

    Вывод:
        0 при успешном выполнении, 1 при ошибке обработки данных или файла

    Ошибки:
        SystemExit: если argparse завершает разбор (например, при --help
            или при пропущенном обязательном параметре)
    """

    args = make_parser().parse_args(argv)
    path = getattr(args, "db", DEFAULT_DB)

    try:
        if args.command == "add":
            student = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": parse_gpa(args.gpa),
            }
            add_student(path, student)
            print("Студент добавлен")
        elif args.command == "list":
            for student in list_students(path, args.sort):
                print(format_student(student))
        elif args.command == "find":
            for student in find_students(path, args.q):
                print(format_student(student))
        elif args.command == "remove":
            print(f"Удалено записей: {remove_student(path, args.fio)}")
        elif args.command == "update":
            fields = {}
            if args.gpa is not None:
                fields["gpa"] = parse_gpa(args.gpa)
            if args.group is not None:
                fields["group"] = args.group
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if update_student(path, args.fio, **fields):
                print("Запись обновлена")
            else:
                print("Студент не найден")
    except (ValueError, KeyError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
