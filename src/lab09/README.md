# Лабораторная работа 9


## Структура файла students.csv

Данные хранятся в `data/lab09/students.csv`. Первая строка содержит имена столбцов `fio,birthdate,group,gpa`. Каждая следующая строка соответствует одной записи Student из ЛР8.

| Столбец | Что хранится | Пример |
|---|---|---|
| `fio` | Фамилия, имя и отчество (ФИО) студента | `Иванов Иван` |
| `birthdate` | Дата рождения в формате `YYYY-MM-DD` (год, месяц, день) | `2007-10-10` |
| `group` | Учебная группа | `БИВТ-26-6-1` |
| `gpa` | Средний балл (Grade Point Average) от 0 до 5 | `4.3` |

## Задание A. `src/lab09/group.py`

### 1. Создание, чтение и запись файла

`ensure_storage` создаёт файл с заголовком и недостающие папки. `load_students` проверяет заголовок и количество столбцов через `csv.DictReader`. Средний балл из CSV сначала переводится из строки в число через `float`, затем запись передаётся в `student_from_dict` из ЛР8. Например, значение `"4.3"` из файла становится числом `4.3`. `save_students` записывает заголовок и список студентов через `csv.DictWriter`.

```python
import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student


def ensure_storage(path: str | Path) -> None:
    """Функция создаёт CSV-файл с заголовком, если файла ещё нет

    Создаёт недостающие родительские папки. Если файл уже есть, его содержимое
    сохраняется.

    Аргументы:
        path: путь к CSV-файлу (строка или объект Path)

    Ошибки:
        OSError: если не удалось создать папку или файл
    """

    path = Path(path)
    if not path.exists():
        save_students(path, [])


def load_students(path: str | Path) -> list[dict]:
    """Функция читает записи студентов из CSV-файла

    Проверяет заголовок и количество столбцов, преобразует gpa из строки
    в float и передаёт каждую запись в student_from_dict из ЛР8.

    Аргументы:
        path: путь к CSV-файлу

    Вывод:
        Список словарей в порядке строк файла. Если файла нет, возвращает []

    Ошибки:
        ValueError: если заголовок, количество столбцов или данные неверны
        OSError: если не удалось прочитать файл
    """

    path = Path(path)
    if not path.exists():
        return []

    students = []
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError("Ожидается заголовок CSV fio,birthdate,group,gpa")

        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Неверное количество столбцов в строке {reader.line_num}")
            try:
                row["gpa"] = float(row["gpa"])
            except ValueError:
                raise ValueError(
                    f"Средний балл в строке {reader.line_num} должен быть числом"
                )
            students.append(student_from_dict(row))
    return students


def save_students(path: str | Path, students: list[dict]) -> None:
    """Функция перезаписывает CSV-файл заголовком и записями студентов

    Аргументы:
        path: путь к CSV-файлу
        students: список словарей с данными студентов

    Ошибки:
        ValueError: если в словаре есть поля, которых нет в заголовке
        OSError: если не удалось создать папку или записать файл
    """

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)
```

### 2. Операции CRUD

CRUD объединяет добавление (Create), чтение (Read), обновление (Update) и удаление (Delete). Путь к файлу передаётся первым аргументом каждой функции. Для изменения данных программа загружает список, меняет его и сохраняет целиком.

| Функция | Результат |
|---|---|
| `add_student` | Проверяет запись и добавляет её в конец списка |
| `list_students` | Возвращает список в порядке файла или сортирует по ФИО (`fio`) либо по возрастанию среднего балла (`gpa`) |
| `find_students` | Возвращает все записи, в которых запрос входит в ФИО без учёта регистра. Запрос `пет` находит `Петров Пётр` |
| `remove_student` | Удаляет все записи с точным совпадением ФИО и возвращает число удалённых записей |
| `update_student` | Изменяет первую запись с точным совпадением ФИО. Возвращает `True`, если запись найдена, или `False`, если её нет |

```python
def add_student(path: str | Path, student: dict) -> None:
    """Функция добавляет запись студента в конец CSV-файла

    Проверяет новую запись и ищет совпадение по полному ФИО перед сохранением.

    Аргументы:
        path: путь к CSV-файлу
        student: словарь с данными нового студента

    Ошибки:
        ValueError: если запись неверна, такое ФИО уже есть или данные файла
            не прошли проверку
        OSError: если не удалось прочитать или записать файл
    """

    validate_student(student)
    student = student_from_dict(student)
    students = load_students(path)
    for record in students:
        if record["fio"] == student["fio"]:
            raise ValueError(f"Студент с ФИО «{student['fio']}» уже есть")

    students.append(student)
    save_students(path, students)


def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    """Функция возвращает список студентов с указанной сортировкой

    Аргументы:
        path: путь к CSV-файлу
        sort_by: поле сортировки, fio или gpa (по умолчанию None)

    Вывод:
        Список записей по возрастанию выбранного поля или в порядке файла
        при sort_by=None

    Ошибки:
        ValueError: если поле сортировки неизвестно или данные файла неверны
        OSError: если не удалось прочитать файл
    """

    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("Сортировка возможна по fio или gpa")

    students = load_students(path)
    if sort_by is None:
        return students
    return sorted(students, key=lambda student: student[sort_by])


def find_students(path: str | Path, substr: str) -> list[dict]:
    """Функция ищет студентов по части ФИО без учёта регистра

    Аргументы:
        path: путь к CSV-файлу
        substr: искомая часть ФИО

    Вывод:
        Список подходящих записей или пустой список, если совпадений нет

    Ошибки:
        ValueError: если данные файла не прошли проверку
        OSError: если не удалось прочитать файл
    """

    query = substr.casefold()
    return [
        student for student in load_students(path)
        if query in student["fio"].casefold()
    ]


def remove_student(path: str | Path, fio: str) -> int:
    """Функция удаляет все записи с указанным ФИО

    Аргументы:
        path: путь к CSV-файлу
        fio: полное ФИО для точного сравнения

    Вывод:
        Количество удалённых записей (0, если совпадений нет)

    Ошибки:
        ValueError: если данные файла не прошли проверку
        OSError: если не удалось прочитать или записать файл
    """

    students = load_students(path)
    remaining = [student for student in students if student["fio"] != fio]
    removed = len(students) - len(remaining)
    if removed:
        save_students(path, remaining)
    return removed


def update_student(path: str | Path, fio: str, **fields: str | int | float) -> bool:
    """Функция изменяет первую запись с указанным ФИО

    Проверяет названия полей и валидирует обновлённую запись перед сохранением.

    Аргументы:
        path: путь к CSV-файлу
        fio: полное ФИО для точного сравнения
        fields: именованные аргументы с новыми значениями birthdate, group или gpa

    Вывод:
        True, если запись найдена, иначе False

    Ошибки:
        KeyError: если передано неизвестное поле
        ValueError: если обновлённая запись или данные файла неверны
        OSError: если не удалось прочитать или записать файл
    """

    for field in fields:
        if field not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле «{field}»")

    students = load_students(path)
    for student in students:
        if student["fio"] == fio:
            student.update(fields)
            validate_student(student)
            save_students(path, students)
            return True
    return False
```

## Задание B. `src/lab09/cli_students.py`

### 1. Подкоманды и параметры

Интерфейс командной строки (CLI, Command-Line Interface) разбирает команды через `argparse`. По умолчанию используется файл `data/lab09/students.csv`. Параметр `--db` задаёт другой путь. Команды `list` и `find` выводят по одной записи на строку через `format_student` из ЛР8.

```python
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
```

### 2. Обработка ошибок

| Ситуация | Реакция программы |
|---|---|
| Заголовок отсутствует или отличается от `fio,birthdate,group,gpa` | `ValueError` |
| В строке CSV лишний или пропущенный столбец | `ValueError` с номером строки |
| Добавляется студент с таким же ФИО | `ValueError`. Новая запись не сохраняется |
| В `update_student` передано неизвестное поле | `KeyError` |
| Средний балл вне диапазона от 0 до 5 | `ValueError`. При запуске через CLI сообщение выводится в поток ошибок, код завершения равен `1` |

## Сценарии демонстрации

### Сценарий 1. Добавление, вывод, обновление, поиск и удаление

Команды выполняются по порядку из корня репозитория `python_labs`. Возраст в выводе зависит от даты запуска.

```text
$ python3 -m src.lab09.cli_students add --fio "Петров Пётр" --birthdate 2008-07-12 --group "БИВТ-26-6-2" --gpa 4.7
Студент добавлен

$ python3 -m src.lab09.cli_students list
Иванов И. (БИВТ-26-6-1), 19 лет, GPA 4.30
Соколова А. (БИВТ-26-6-1), 18 лет, GPA 3.90
Петров П. (БИВТ-26-6-2), 18 лет, GPA 4.70

$ python3 -m src.lab09.cli_students list --sort gpa
Соколова А. (БИВТ-26-6-1), 18 лет, GPA 3.90
Иванов И. (БИВТ-26-6-1), 19 лет, GPA 4.30
Петров П. (БИВТ-26-6-2), 18 лет, GPA 4.70

$ python3 -m src.lab09.cli_students update --fio "Петров Пётр" --gpa 4.9
Запись обновлена

$ python3 -m src.lab09.cli_students find --q "пет"
Петров П. (БИВТ-26-6-2), 18 лет, GPA 4.90

$ python3 -m src.lab09.cli_students remove --fio "Петров Пётр"
Удалено записей: 1
```

![Добавление студента](../../images/lab09/img01.png)

*Рис. 1. Добавление Петрова Петра со средним баллом 4.7.*

![Список студентов с сортировкой и без](../../images/lab09/img02.png)

*Рис. 2. Список в порядке файла и по возрастанию среднего балла.*

![Обновление записи и поиск](../../images/lab09/img03.png)

*Рис. 3. Поиск показывает обновлённый средний балл 4.90.*

![Удаление записи](../../images/lab09/img04.png)

*Рис. 4. Удалена одна запись.*

В итоговом файле `data/lab09/students.csv` остаются две исходные записи.

```csv
fio,birthdate,group,gpa
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
Соколова Анна,2008-05-15,БИВТ-26-6-1,3.9
```

### Сценарий 2. Добавление с неверным средним баллом

После команды добавления `echo $?` выводит код её завершения.

```text
$ python3 -m src.lab09.cli_students add --fio "Петров Пётр" --birthdate 2008-07-12 --group "БИВТ-26-6-2" --gpa 6
Ошибка: Поле 'gpa' должно быть в диапазоне от 0 до 5, получено 6.0
$ echo $?
1
```

![Ошибка при добавлении с неверным средним баллом](../../images/lab09/img05.png)

*Рис. 5. Запись с баллом 6 отклонена, код завершения равен 1.*

### Файлы данных

| Файл | Назначение |
|---|---|
| `data/lab09/students.csv` | Хранилище записей студентов. После демонстрации в нём остаются две исходные записи |
