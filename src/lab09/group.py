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
