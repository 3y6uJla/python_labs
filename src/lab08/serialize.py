import json
from pathlib import Path

from src.lab08.models import format_student, student_from_dict, student_to_dict


def students_to_json(students: list[dict], path: str | Path) -> None:
    """Функция сохраняет список студентов в JSON-файл

    Каждая запись перед сохранением проверяется и копируется через
    student_to_dict. Папка для выходного файла создаётся автоматически.

    Аргументы:
        students: список словарей-записей студентов
        path: путь к выходному JSON-файлу

    Вывод:
        Ничего не возвращает, создаёт (или перезаписывает) JSON-файл в UTF-8

    Ошибки:
        ValueError: если students не список или какая-то запись невалидна
    """

    if not isinstance(students, list):
        raise ValueError("Ожидается список записей студентов")

    data = [student_to_dict(s) for s in students]

    out_file = Path(path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path: str | Path) -> list[dict]:
    """Функция читает список студентов из JSON-файла с политикой skip

    Каждая запись прогоняется через student_from_dict. Битые записи
    пропускаются, а в конце в консоль выводится, сколько записей пропущено
    и по какой причине.

    Аргументы:
        path: путь к входному JSON-файлу

    Вывод:
        Список валидных записей студентов

    Ошибки:
        FileNotFoundError: если файл не найден
        ValueError: если JSON битый или корень файла не является списком
    """

    in_file = Path(path)
    if not in_file.is_file():
        raise FileNotFoundError(f"Файл не найден: {in_file}")

    with open(in_file, "r", encoding="utf-8") as f:
        try:
            raw_data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Битый JSON в файле {in_file.name}: {e.msg}, строка {e.lineno}")

    if not isinstance(raw_data, list):
        raise ValueError("JSON-файл должен содержать массив (список) записей")

    students = []
    skipped = []
    for i, item in enumerate(raw_data, start=1):
        try:
            students.append(student_from_dict(item))
        except ValueError as e:
            skipped.append((i, str(e)))

    if skipped:
        print(f"Пропущено битых записей: {len(skipped)}")
        for idx, reason in skipped:
            print(f"  Запись #{idx}: {reason}")

    return students


def main() -> None:
    print("1. Чтение корректного файла data/lab08/students_input.json:")
    students = students_from_json("data/lab08/students_input.json")
    for s in students:
        print(" ", format_student(s))

    print("\n2. Сохранение в data/lab08/students_output.json и обратное чтение:")
    students_to_json(students, "data/lab08/students_output.json")
    reloaded = students_from_json("data/lab08/students_output.json")
    print(f"  Записано: {len(students)}, прочитано обратно: {len(reloaded)}")
    print(f"  Списки полностью совпадают: {students == reloaded}")

    print("\n3. Чтение файла с битыми записями data/lab08/students_bad.json (политика skip):")
    valid_from_bad = students_from_json("data/lab08/students_bad.json")
    print(f"  Успешно загружено корректных записей: {len(valid_from_bad)}")
    for s in valid_from_bad:
        print(" ", format_student(s))


if __name__ == "__main__":
    main()