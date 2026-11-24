import random
import timeit
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab07.check import check_search, check_sorting, check_two_sum
from src.lab07.search import (
    binary_search,
    linear_search,
    two_sum_brute,
    two_sum_fast,
)
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort

SEED = 42
SORT_SIZES = (1_000, 10_000, 100_000)
SLOW_LIMIT = 10_000
SEARCH_N = 100_000
SEARCH_QUERIES = 10_000
TWO_SUM_SIZES = (1_000, 10_000)
CSV_PATH = "data/lab07/bench.csv"


def measure(func, repeat: int) -> float:
    """Функция замеряет время func в секундах

    Аргументы:
        func: функция без аргументов
        repeat: сколько раз повторить замер

    Вывод:
        Минимальное время из всех повторов
    """

    return min(timeit.repeat(func, number=1, repeat=repeat))


def fmt(seconds: float) -> str:
    """Функция переводит секунды в строку с 6 знаками после запятой"""

    return f"{seconds:.6f}"


def bench_sorts() -> list[tuple]:
    """Функция замеряет три свои сортировки и sorted на разных n

    Для квадратичных сортировок на n больше SLOW_LIMIT замер не делается,
    в таблицу пишется "> 60".
    """

    rows = []
    own = (
        ("bubble_sort", bubble_sort),
        ("insertion_sort", insertion_sort),
        ("selection_sort", selection_sort),
    )
    for n in SORT_SIZES:
        data = [random.randint(0, 10**6) for _ in range(n)]
        rows.append(("sort", n, "sorted", fmt(measure(lambda: sorted(data), 5))))
        for name, fn in own:
            if n > SLOW_LIMIT:
                rows.append(("sort", n, name, "> 60"))
                continue
            repeat = 3 if n <= 1_000 else 1
            rows.append(("sort", n, name, fmt(measure(lambda: fn(data), repeat))))
    return rows


def bench_search() -> list[tuple]:
    """Функция замеряет линейный и бинарный поиск на 10 000 запросов

    Время сортировки для бинарного поиска записывается отдельной строкой.
    """

    data = [random.randint(0, 10**6) for _ in range(SEARCH_N)]
    queries = [random.choice(data) for _ in range(SEARCH_QUERIES)]
    rows = []

    def run_linear():
        for x in queries:
            linear_search(data, x)

    rows.append(("search", SEARCH_N, "linear_search", fmt(measure(run_linear, 1))))

    rows.append(("search", SEARCH_N, "sorted (для бинарного)", fmt(measure(lambda: sorted(data), 5))))
    sorted_data = sorted(data)

    def run_binary():
        for x in queries:
            binary_search(sorted_data, x)

    rows.append(("search", SEARCH_N, "binary_search", fmt(measure(run_binary, 5))))
    return rows


def bench_two_sum() -> list[tuple]:
    """Функция замеряет two_sum_brute и two_sum_fast

    Нужная пара стоит в конце списка, поэтому перебор проходит все пары.
    """

    rows = []
    for n in TWO_SUM_SIZES:
        nums = [random.randint(0, 10**9) for _ in range(n)]
        target = nums[-2] + nums[-1]
        repeat = 3 if n <= 1_000 else 1
        rows.append(("two_sum", n, "two_sum_brute", fmt(measure(lambda: two_sum_brute(nums, target), repeat))))
        rows.append(("two_sum", n, "two_sum_fast", fmt(measure(lambda: two_sum_fast(nums, target), 5))))
    return rows


def print_table(rows: list[tuple]) -> None:
    """Функция печатает таблицу замеров с выравниванием"""

    print(f"{'task':<9}{'n':>9}  {'impl':<24}{'seconds':>12}")
    print("-" * 56)
    for task, n, impl, seconds in rows:
        print(f"{task:<9}{n:>9}  {impl:<24}{seconds:>12}")


def main() -> None:
    random.seed(SEED)
    for fn in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(fn)
    check_search()
    check_two_sum()

    random.seed(SEED)
    rows = bench_sorts() + bench_search() + bench_two_sum()

    print_table(rows)
    Path("data/lab07").mkdir(parents=True, exist_ok=True)
    write_csv(rows, CSV_PATH, header=("task", "n", "impl", "seconds"))


if __name__ == "__main__":
    main()
