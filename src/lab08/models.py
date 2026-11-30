from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def validate_student(rec: dict) -> None:
    """Функция проверяет словарь-запись студента

    Проверяет тип записи, точный набор ключей STUDENT_FIELDS и корректность
    значения каждого поля.

    Аргументы:
        rec: словарь с данными студента

    Ошибки:
        ValueError: если rec не словарь, не совпадает набор ключей или
            какое-то поле имеет неверный тип или значение
    """

    if not isinstance(rec, dict):
        raise ValueError("Запись студента должна быть словарём")

    keys = set(rec.keys())
    expected = set(STUDENT_FIELDS)
    if keys != expected:
        missing = sorted(expected - keys)
        extra = sorted(keys - expected, key=str)
        parts = []
        if missing:
            parts.append(f"нет полей {missing}")
        if extra:
            parts.append(f"лишние поля {extra}")
        raise ValueError(f"Неверный набор ключей: {', '.join(parts)}")

    fio = rec["fio"]
    if not isinstance(fio, str) or fio.strip() == "":
        raise ValueError("Поле 'fio' должно быть непустой строкой")

    group = rec["group"]
    if not isinstance(group, str) or group.strip() == "":
        raise ValueError("Поле 'group' должно быть непустой строкой")

    birthdate = rec["birthdate"]
    if not isinstance(birthdate, str):
        raise ValueError("Поле 'birthdate' должно быть строкой в формате YYYY-MM-DD")
    try:
        b = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError(
            f"Неверная дата рождения '{birthdate}': ожидается существующая дата YYYY-MM-DD"
        )
    if birthdate != b.isoformat():
        raise ValueError(f"Дата рождения '{birthdate}' должна быть в формате YYYY-MM-DD")
    if b > date.today():
        raise ValueError(f"Дата рождения '{birthdate}' не может быть в будущем")

    gpa = rec["gpa"]
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("Поле 'gpa' должно быть числом (int или float)")
    if not (0 <= gpa <= 5):
        raise ValueError(f"Поле 'gpa' должно быть в диапазоне от 0 до 5, получено {gpa}")


def make_student(fio: str, birthdate: str, group: str, gpa: float | int) -> dict:
    """Функция создаёт и валидирует запись студента

    Аргументы:
        fio: ФИО студента (непустая строка)
        birthdate: дата рождения в формате YYYY-MM-DD
        group: учебная группа (непустая строка)
        gpa: средний балл от 0 до 5 (int приводится к float)

    Вывод:
        Словарь с ключами из STUDENT_FIELDS

    Ошибки:
        ValueError: если хотя бы одно поле не прошло проверку
    """

    rec = {
        "fio": fio.strip() if isinstance(fio, str) else fio,
        "birthdate": birthdate,
        "group": group.strip() if isinstance(group, str) else group,
        "gpa": gpa,
    }
    validate_student(rec)
    rec["gpa"] = float(rec["gpa"])
    return rec


def student_age(rec: dict, today: date | None = None) -> int:
    """Функция вычисляет количество полных лет студента на дату today

    Аргументы:
        rec: словарь с данными студента
        today: объект date, на который считается возраст (по умолчанию date.today())

    Вывод:
        Количество полных лет (int)

    Ошибки:
        ValueError: если запись или today некорректны
    """

    validate_student(rec)
    b = date.fromisoformat(rec["birthdate"])
    if today is None:
        today = date.today()
    elif type(today) is not date:
        raise ValueError("Параметр 'today' должен быть объектом date")
    if today < b:
        raise ValueError("Параметр 'today' не может быть раньше даты рождения")
    age = today.year - b.year
    if (today.month, today.day) < (b.month, b.day):
        age -= 1
    return age


def _years_word(age: int) -> str:
    """Функция подбирает слово 'год', 'года' или 'лет' для числа age"""

    if 11 <= age % 100 <= 14:
        return "лет"
    last = age % 10
    if last == 1:
        return "год"
    if 2 <= last <= 4:
        return "года"
    return "лет"


def format_student(rec: dict) -> str:
    """Функция возвращает строку для красивого вывода студента

    Инициалы формируются по логике из ЛР1 (разбиение ФИО через split).

    Аргументы:
        rec: словарь с данными студента

    Вывод:
        Строка вида 'Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30'

    Ошибки:
        ValueError: если запись студента невалидна
    """

    validate_student(rec)
    parts = rec["fio"].split()
    if len(parts) >= 2:
        initials = "".join(f"{part[0]}." for part in parts[1:])
        short_fio = f"{parts[0]} {initials}"
    else:
        short_fio = parts[0]

    age = student_age(rec)
    word = _years_word(age)
    return f"{short_fio} ({rec['group']}), {age} {word}, GPA {rec['gpa']:.2f}"


def student_to_dict(rec: dict) -> dict:
    """Функция возвращает валидную копию записи студента для сериализации

    Аргументы:
        rec: словарь с данными студента

    Вывод:
        Новый словарь с теми же полями (не ссылка на исходный rec)

    Ошибки:
        ValueError: если запись студента невалидна
    """

    validate_student(rec)
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": float(rec["gpa"]),
    }


def student_from_dict(d: dict) -> dict:
    """Функция десериализует запись студента из словаря с валидацией

    Аргументы:
        d: исходный словарь (например, прочитанный из JSON)

    Вывод:
        Валидная запись студента с gpa типа float

    Ошибки:
        ValueError: если d не словарь, не совпадают ключи или поля невалидны
    """

    if not isinstance(d, dict):
        raise ValueError("Запись должна быть словарём")
    if set(d.keys()) != set(STUDENT_FIELDS):
        validate_student(d)
    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])


def main() -> None:
    s = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
    print("Создан студент:", s)
    print("Красивый вывод:", format_student(s))

    s_sep = make_student("Петрова Анна Сергеевна", "2007-09-20", "БИВТ-26-6-1", 5)
    print(
        "Возраст 2007-09-20 на 2026-09-19:",
        student_age(s_sep, today=date(2026, 9, 19)),
    )
    print(
        "Возраст 2007-09-20 на 2026-09-20:",
        student_age(s_sep, today=date(2026, 9, 20)),
    )

    copy_s = student_to_dict(s)
    print("student_to_dict возвращает копию (copy_s is not s):", copy_s is not s)

    restored = student_from_dict(
        {
            "fio": "Сидоров Олег Дмитриевич",
            "birthdate": "2008-01-10",
            "group": "БИВТ-26-6-2",
            "gpa": 4,
        }
    )
    print("student_from_dict (int gpa -> float):", restored)

    print("\nПроверка ошибок валидации:")
    bad_cases = [
        ("неверная дата 2003-02-30", ("Иванов И.И.", "2003-02-30", "БИВТ-26-6-1", 4.0)),
        ("gpa = 7", ("Иванов И.И.", "2007-05-14", "БИВТ-26-6-1", 7)),
        ("дата в будущем", ("Иванов И.И.", "2030-01-01", "БИВТ-26-6-1", 4.0)),
        ("пустое ФИО", ("   ", "2007-05-14", "БИВТ-26-6-1", 4.0)),
        ("gpa = True (bool)", ("Иванов И.И.", "2007-05-14", "БИВТ-26-6-1", True)),
    ]
    for label, args in bad_cases:
        try:
            make_student(*args)
        except ValueError as e:
            print(f"  [{label}] -> ValueError: {e}")

    try:
        validate_student({"fio": "Иванов И.И.", "birthdate": "2007-05-14", "group": "БИВТ-26-6-1"})
    except ValueError as e:
        print(f"  [нет поля gpa] -> ValueError: {e}")


if __name__ == "__main__":
    main()