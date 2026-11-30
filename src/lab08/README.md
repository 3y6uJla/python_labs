# Лабораторная работа 8


## Структура записи Student

Запись студента представлена словарем (`dict`) с фиксированным набором ключей из константы `STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")`:

| Поле | Тип | Описание |
|---|---|---|
| `fio` | `str` | ФИО студента, непустая строка |
| `birthdate` | `str` | Дата рождения в формате `YYYY-MM-DD`, дата существует и не в будущем |
| `group` | `str` | Учебная группа, например `БИВТ-26-6-1`, непустая строка |
| `gpa` | `float` | Средний балл в диапазоне от `0` до `5` (`int` приводится к `float`, `bool` запрещен) |

## Задание A. `src/lab08/models.py`

### 1. Валидация и конструктор: `validate_student` и `make_student`

Функция `validate_student` проверяет, что передан словарь, набор его ключей совпадает с `STUDENT_FIELDS` (нет пропущенных и лишних полей), а все значения корректны: `fio` и `group` не пустые после `strip()`, дата разбирается через `date.fromisoformat`, имеет вид `YYYY-MM-DD` и не больше сегодняшней, `gpa` является числом (`int` или `float`, но не `bool`) в диапазоне `0 <= gpa <= 5`. При любой ошибке вызывается `ValueError`.

Функция `make_student` обрезает пробелы по краям `fio` и `group`, проверяет словарь через `validate_student`, приводит `gpa` к `float` и возвращает готовый словарь.

```python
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
```

### 2. Возраст и форматирование: `student_age` и `format_student`

Функция `student_age` считает количество полных лет на дату `today` (если `today` не передан, берется `date.today()`). Из разницы годов вычитается `1`, если месяц и день рождения еще не наступили в текущем году. Если `today` передан явно, он должен быть объектом `date` и не может быть раньше даты рождения.

Функция `format_student` собирает инициалы из ФИО через `split()` (по логике из ЛР1), подбирает правильное слово (`год`, `года` или `лет`) и возвращает строку вида `Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30`.

```python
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
```

### 3. Преобразование в словарь и обратно: `student_to_dict` и `student_from_dict`

Функция `student_to_dict` проверяет запись и возвращает новый словарь с теми же полями (копию, а не ссылку на исходный объект), чтобы изменение копии не затронуло оригинал. Функция `student_from_dict` проверяет входной словарь из JSON, приводит `gpa` к `float` и возвращает валидную запись через `make_student`.

```python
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
```

### 4. Проверка модуля `models.py`

```python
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
```

Запуск: `python3 -m src.lab08.models`

```
Создан студент: {'fio': 'Иванов Иван Иванович', 'birthdate': '2007-05-14', 'group': 'БИВТ-26-6-1', 'gpa': 4.3}
Красивый вывод: Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30
Возраст 2007-09-20 на 2026-09-19: 18
Возраст 2007-09-20 на 2026-09-20: 19
student_to_dict возвращает копию (copy_s is not s): True
student_from_dict (int gpa -> float): {'fio': 'Сидоров Олег Дмитриевич', 'birthdate': '2008-01-10', 'group': 'БИВТ-26-6-2', 'gpa': 4.0}

Проверка ошибок валидации:
  [неверная дата 2003-02-30] -> ValueError: Неверная дата рождения '2003-02-30': ожидается существующая дата YYYY-MM-DD
  [gpa = 7] -> ValueError: Поле 'gpa' должно быть в диапазоне от 0 до 5, получено 7
  [дата в будущем] -> ValueError: Дата рождения '2030-01-01' не может быть в будущем
  [пустое ФИО] -> ValueError: Поле 'fio' должно быть непустой строкой
  [gpa = True (bool)] -> ValueError: Поле 'gpa' должно быть числом (int или float)
  [нет поля gpa] -> ValueError: Неверный набор ключей: нет полей ['gpa']
```

![Проверка модуля models.py](../../images/lab08/img01.png)

*Рис. 1. Результат проверки модели студента и валидации в `models.py`.*

## Задание B. `src/lab08/serialize.py`

### 1. Функции `students_to_json` и `students_from_json`

Функция `students_to_json` пропускает каждую запись через `student_to_dict`, создает родительскую папку при необходимости и записывает массив объектов в JSON в кодировке UTF-8 (`ensure_ascii=False`, `indent=2`).

Функция `students_from_json` читает JSON-массив и каждую запись проверяет через `student_from_dict`. Выбрана политика обработки битых записей **skip**:

- если файл отсутствует (`FileNotFoundError`), сам JSON синтаксически поврежден или его корень не является списком (`ValueError`), программа завершается с ошибкой;
- если ошибка внутри отдельной записи студента (неверная дата, `gpa` вне диапазона, отсутствует поле), битая запись пропускается, а загрузка остальных продолжается;
- в конце в консоль выводится количество пропущенных записей и причина ошибки для каждой из них с номером записи.

```python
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
```

### 2. Обработка ошибок

| Ситуация | Реакция программы |
|---|---|
| Входного файла нет | `FileNotFoundError` |
| Синтаксически битый JSON | `ValueError` с текстом ошибки и номером строки |
| Корень JSON не список (например, словарь или число) | `ValueError` |
| В `students_to_json` передан не список или невалидная запись | `ValueError` |
| В `students_from_json` у записи неверный набор ключей | Запись пропускается (политика `skip`), причина выводится в консоль |
| В `students_from_json` несуществующая дата или дата в будущем | Запись пропускается (политика `skip`), причина выводится в консоль |
| В `students_from_json` `gpa` не число, `bool` или вне диапазона `0..5` | Запись пропускается (политика `skip`), причина выводится в консоль |

### 3. Проверка модуля `serialize.py`

```python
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
```

Запуск: `python3 -m src.lab08.serialize`

```
1. Чтение корректного файла data/lab08/students_input.json:
  Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30
  Петрова А.С. (БИВТ-26-6-1), 19 лет, GPA 5.00
  Сидоров О.Д. (БИВТ-26-6-2), 18 лет, GPA 3.85
  Кузнецова М.А. (БИВТ-26-6-1), 19 лет, GPA 4.70

2. Сохранение в data/lab08/students_output.json и обратное чтение:
  Записано: 4, прочитано обратно: 4
  Списки полностью совпадают: True

3. Чтение файла с битыми записями data/lab08/students_bad.json (политика skip):
Пропущено битых записей: 3
  Запись #2: Неверная дата рождения '2003-02-30': ожидается существующая дата YYYY-MM-DD
  Запись #3: Поле 'gpa' должно быть в диапазоне от 0 до 5, получено 7
  Запись #4: Неверный набор ключей: нет полей ['gpa']
  Успешно загружено корректных записей: 2
  Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30
  Соколова Д.М. (БИВТ-26-6-1), 18 лет, GPA 4.90
```

![Проверка модуля serialize.py](../../images/lab08/img02.png)

*Рис. 2. Результат проверки сериализации, десериализации и политики `skip` в `serialize.py`.*

## Сценарии демонстрации

### Сценарий 1. Корректные записи туда-обратно

Входной файл `data/lab08/students_input.json` (у Петровой А.С. балл указан целым числом `5`):

```json
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  },
  {
    "fio": "Петрова Анна Сергеевна",
    "birthdate": "2007-09-20",
    "group": "БИВТ-26-6-1",
    "gpa": 5
  },
  {
    "fio": "Сидоров Олег Дмитриевич",
    "birthdate": "2008-01-10",
    "group": "БИВТ-26-6-2",
    "gpa": 3.85
  },
  {
    "fio": "Кузнецова Мария Алексеевна",
    "birthdate": "2006-12-03",
    "group": "БИВТ-26-6-1",
    "gpa": 4.7
  }
]
```

Выходной файл `data/lab08/students_output.json` после `students_from_json` и `students_to_json` (целое число `5` приведено к `5.0`):

```json
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  },
  {
    "fio": "Петрова Анна Сергеевна",
    "birthdate": "2007-09-20",
    "group": "БИВТ-26-6-1",
    "gpa": 5.0
  },
  {
    "fio": "Сидоров Олег Дмитриевич",
    "birthdate": "2008-01-10",
    "group": "БИВТ-26-6-2",
    "gpa": 3.85
  },
  {
    "fio": "Кузнецова Мария Алексеевна",
    "birthdate": "2006-12-03",
    "group": "БИВТ-26-6-1",
    "gpa": 4.7
  }
]
```

### Сценарий 2. Файл с битыми записями (`data/lab08/students_bad.json`)

В файле 5 записей: 1-я и 5-я корректные, 2-я содержит несуществующую дату `2003-02-30`, у 3-й `gpa` равен `7`, у 4-й отсутствует ключ `gpa`:

```json
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  },
  {
    "fio": "Смирнов Алексей Петрович",
    "birthdate": "2003-02-30",
    "group": "БИВТ-26-6-1",
    "gpa": 4.1
  },
  {
    "fio": "Орлова Елена Викторовна",
    "birthdate": "2007-03-15",
    "group": "БИВТ-26-6-2",
    "gpa": 7
  },
  {
    "fio": "Волков Дмитрий Игоревич",
    "birthdate": "2007-11-22",
    "group": "БИВТ-26-6-1"
  },
  {
    "fio": "Соколова Дарья Михайловна",
    "birthdate": "2008-04-08",
    "group": "БИВТ-26-6-1",
    "gpa": 4.9
  }
]
```

При вызове `students_from_json("data/lab08/students_bad.json")` битые записи #2, #3 и #4 пропускаются с выводом причины в консоль, а функция возвращает список из 2 корректных записей.

### Файлы данных

| Файл | Назначение |
|---|---|
| `data/lab08/students_input.json` | Входной JSON с 4 корректными записями студентов |
| `data/lab08/students_output.json` | Выходной JSON после сериализации через `students_to_json` |
| `data/lab08/students_bad.json` | Тестовый JSON с 2 корректными и 3 битыми записями |
