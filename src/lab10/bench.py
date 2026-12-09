"""Замеры операций с list, deque и односвязным списком."""

import timeit
from collections import deque
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def bench_queue(n: int) -> tuple[float, float]:
    """Измерить время удаления элементов из начала list и deque.

    Аргументы:
        n: неотрицательное целое число, размер очередей и число удалений.

    Вывод:
        Кортеж из двух времён в секундах: сначала для list, затем для deque.

    Ошибки:
        TypeError: если n нельзя передать в range как целое число.

    Асимптотика:
        O(n*n)
    """
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit("lst.pop(0)", globals={"lst": lst}, number=n)
    t_deque = timeit.timeit("dq.popleft()", globals={"dq": dq}, number=n)
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """Измерить время вставки в начало list и связного списка.

    Аргументы:
        n: неотрицательное целое число, количество вставок в каждую структуру.

    Вывод:
        Кортеж из двух времён в секундах: сначала для list, затем для ll_prepend.

    Ошибки:
        TypeError: если n нельзя передать в range как целое число.

    Асимптотика:
        O(n*n)
    """
    values = range(n)
    t_list = timeit.timeit(
        "for value in values:\n    lst.insert(0, value)",
        setup="lst = []",
        globals={"values": values},
        number=1,
    )
    t_linked = timeit.timeit(
        "for value in values:\n    head = ll_prepend(head, value)",
        setup="head = None",
        globals={"values": values, "ll_prepend": ll_prepend},
        number=1,
    )
    return t_list, t_linked


def main() -> None:
    """Запустить бенчмарки, вывести таблицу и сохранить её в CSV.

    Аргументы:
        Нет. Число операций для замеров задано внутри функции.

    Вывод:
        None. Таблица выводится в консоль и записывается в data/lab10/bench.csv.

    Ошибки:
        OSError: если не удалось создать каталог или записать файл.

    Асимптотика:
        O(n*n)
    """
    rows = []
    for n in (10_000, 100_000):
        t_list, t_deque = bench_queue(n)
        rows.append(("Очередь (deque)", n, t_list, t_deque, t_list / t_deque))

        t_list, t_linked = bench_prepend(n)
        rows.append(("Вставка (ll_prepend)", n, t_list, t_linked, t_list / t_linked))

    header = ("Операция", "n", "list (с)", "deque/ll (с)", "list / deque/ll")
    print(f"{header[0]:<22} {header[1]:>7} {header[2]:>12} {header[3]:>12} {header[4]:>16}")
    for operation, n, t_list, t_other, ratio in rows:
        print(f"{operation:<22} {n:>7} {t_list:>12.6f} {t_other:>12.6f} {ratio:>16.2f}")

    path = Path(__file__).resolve().parents[2] / "data" / "lab10" / "bench.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    write_csv(rows, path, header)


if __name__ == "__main__":
    main()
