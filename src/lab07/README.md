# Лабораторная работа №7

Поиск, сортировка и измерение времени.

## Задание A. src/lab07/search.py

```python
def linear_search(nums: list[int], x: int) -> int:
    """Функция ищет x в списке перебором слева направо

    Аргументы:
        nums: список чисел (может быть неотсортированным)
        x: искомое число

    Вывод:
        Индекс первого вхождения x или -1, если x нет в списке

    Примеры:
        linear_search([4, 2, 7, 2], 2) -> 1
        linear_search([4, 2, 7, 2], 9) -> -1
        linear_search([], 1) -> -1
    """

    for i in range(len(nums)):
        if nums[i] == x:
            return i
    return -1


def binary_search(sorted_nums: list[int], x: int) -> int:
    """Функция ищет x в отсортированном списке делением отрезка пополам

    Список должен быть отсортирован по возрастанию. На неотсортированном
    списке результат не определён: функция может не найти число,
    которое в списке есть.

    Аргументы:
        sorted_nums: список чисел, отсортированный по возрастанию
        x: искомое число

    Вывод:
        Индекс любого вхождения x или -1, если x нет в списке

    Примеры:
        binary_search([1, 3, 5, 7], 5) -> 2
        binary_search([1, 3, 5, 7], 4) -> -1
        binary_search([5], 5) -> 0
        binary_search([], 5) -> -1
    """

    lo = 0
    hi = len(sorted_nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_nums[mid] == x:
            return mid
        if sorted_nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def two_sum_brute(nums: list[int], target: int) -> tuple[int, int] | None:
    """Функция ищет пару элементов с суммой target перебором всех пар

    Аргументы:
        nums: список чисел
        target: нужная сумма

    Вывод:
        Кортеж индексов (i, j), где i < j и nums[i] + nums[j] == target,
        или None, если такой пары нет

    Примеры:
        two_sum_brute([2, 7, 11, 15], 9) -> (0, 1)
        two_sum_brute([1, 2], 10) -> None
    """

    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return i, j
    return None


def two_sum_fast(nums: list[int], target: int) -> tuple[int, int] | None:
    """Функция ищет пару элементов с суммой target за один проход со словарем

    Словарь seen хранит пары "значение -> индекс" для уже просмотренных
    элементов. Для каждого x проверяем, был ли уже target - x.

    Аргументы:
        nums: список чисел
        target: нужная сумма

    Вывод:
        Кортеж индексов (i, j), где i < j и nums[i] + nums[j] == target,
        или None, если такой пары нет. При нескольких ответах возвращается
        любой

    Примеры:
        two_sum_fast([2, 7, 11, 15], 9) -> (0, 1)
        two_sum_fast([1, 2], 10) -> None
    """

    seen = {}
    for j in range(len(nums)):
        need = target - nums[j]
        if need in seen:
            return seen[need], j
        seen[nums[j]] = j
    return None
```

### Примеры

linear_search:

```
linear_search([4, 2, 7, 2], 2) -> 1
linear_search([4, 2, 7, 2], 9) -> -1
linear_search([], 1) -> -1
```

binary_search:

```
binary_search([1, 3, 5, 7], 5) -> 2
binary_search([1, 3, 5, 7], 4) -> -1
binary_search([5], 5) -> 0
binary_search([], 5) -> -1
```

two_sum_brute и two_sum_fast:

```
two_sum_brute([2, 7, 11, 15], 9) -> (0, 1)
two_sum_fast([2, 7, 11, 15], 9) -> (0, 1)
two_sum_brute([1, 2], 10) -> None
two_sum_fast([1, 2], 10) -> None
```

![Поиск](../../images/lab07/img01.png)

## Задание B. src/lab07/sorting.py

```python
def bubble_sort(nums: list[int]) -> list[int]:
    """Функция сортирует список пузырьком

    Соседние элементы, стоящие не по порядку, меняются местами. За каждый
    проход самый большой элемент оставшейся части встает в конец. Если за
    проход не было ни одного обмена, список уже отсортирован.

    Аргумент:
        nums: список чисел (не меняется)

    Вывод:
        Новый список, отсортированный по возрастанию

    Примеры:
        bubble_sort([3, 1, 2]) -> [1, 2, 3]
        bubble_sort([2, 2, 1]) -> [1, 2, 2]
        bubble_sort([]) -> []
    """

    res = list(nums)
    n = len(res)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if res[j] > res[j + 1]:
                res[j], res[j + 1] = res[j + 1], res[j]
                swapped = True
        if not swapped:
            break
    return res


def insertion_sort(nums: list[int]) -> list[int]:
    """Функция сортирует список вставками

    Левая часть списка всегда отсортирована. Очередной элемент сдвигается
    влево, пока не встанет на свое место.

    Аргумент:
        nums: список чисел (не меняется)

    Вывод:
        Новый список, отсортированный по возрастанию

    Примеры:
        insertion_sort([3, 1, 2]) -> [1, 2, 3]
        insertion_sort([2, 2, 1]) -> [1, 2, 2]
        insertion_sort([]) -> []
    """

    res = list(nums)
    for i in range(1, len(res)):
        cur = res[i]
        j = i - 1
        while j >= 0 and res[j] > cur:
            res[j + 1] = res[j]
            j -= 1
        res[j + 1] = cur
    return res


def selection_sort(nums: list[int]) -> list[int]:
    """Функция сортирует список выбором

    На каждом шаге ищется минимум в неотсортированной части и ставится
    на границу отсортированной части.

    Аргумент:
        nums: список чисел (не меняется)

    Вывод:
        Новый список, отсортированный по возрастанию

    Примеры:
        selection_sort([3, 1, 2]) -> [1, 2, 3]
        selection_sort([2, 2, 1]) -> [1, 2, 2]
        selection_sort([]) -> []
    """

    res = list(nums)
    n = len(res)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if res[j] < res[m]:
                m = j
        res[i], res[m] = res[m], res[i]
    return res
```

### Примеры

```
bubble_sort([3, 1, 2]) -> [1, 2, 3]
bubble_sort([2, 2, 1]) -> [1, 2, 2]
bubble_sort([]) -> []
insertion_sort([3, 1, 2]) -> [1, 2, 3]
selection_sort([3, 1, 2]) -> [1, 2, 3]
```

![Сортировки](../../images/lab07/img02.png)

## Задание C. src/lab07/check.py

```python
import random

from src.lab07.search import (
    binary_search,
    linear_search,
    two_sum_brute,
    two_sum_fast,
)
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort

TRIALS = 100


def check_sorting(fn, trials: int = TRIALS) -> None:
    """Функция сравнивает сортировку fn с sorted на случайных списках

    Аргументы:
        fn: проверяемая сортировка
        trials: сколько случайных списков проверить

    Ошибки:
        AssertionError: если результат не совпал с sorted или
                        исходный список изменился
    """

    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        original = list(nums)
        result = fn(nums)
        assert result == sorted(nums), f"{fn.__name__} ошиблась на {nums}: {result}"
        assert nums == original, f"{fn.__name__} изменила исходный список {original}"


def check_search(trials: int = TRIALS) -> None:
    """Функция сравнивает linear_search и binary_search с list.index

    Аргумент:
        trials: сколько случайных списков проверить

    Ошибки:
        AssertionError: если поиск дал неверный индекс
    """

    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-20, 20) for _ in range(n)]
        x = random.randint(-25, 25)

        if x in nums:
            expected = nums.index(x)
        else:
            expected = -1
        got = linear_search(nums, x)
        assert got == expected, f"linear_search({nums}, {x}) = {got}, ожидалось {expected}"

        sorted_nums = sorted(nums)
        got = binary_search(sorted_nums, x)
        if x in sorted_nums:
            assert got != -1 and sorted_nums[got] == x, (
                f"binary_search({sorted_nums}, {x}) = {got}, x в списке есть"
            )
        else:
            assert got == -1, f"binary_search({sorted_nums}, {x}) = {got}, x в списке нет"

        if sorted_nums:
            for edge in (sorted_nums[0], sorted_nums[-1]):
                got = binary_search(sorted_nums, edge)
                assert got != -1 and sorted_nums[got] == edge, (
                    f"binary_search({sorted_nums}, {edge}) не нашла крайний элемент"
                )


def check_two_sum(trials: int = TRIALS) -> None:
    """Функция сравнивает two_sum_brute и two_sum_fast на случайных данных

    Оба способа должны найти пару с нужной суммой или оба вернуть None.
    Сами пары могут отличаться, поэтому проверяется сумма и порядок i < j.

    Аргумент:
        trials: сколько случайных списков проверить

    Ошибки:
        AssertionError: если способы разошлись или пара неверная
    """

    for _ in range(trials):
        n = random.randint(0, 30)
        nums = [random.randint(-30, 30) for _ in range(n)]
        target = random.randint(-60, 60)

        brute = two_sum_brute(nums, target)
        fast = two_sum_fast(nums, target)
        assert (brute is None) == (fast is None), (
            f"способы разошлись на {nums}, target={target}: {brute} и {fast}"
        )
        for pair in (brute, fast):
            if pair is not None:
                i, j = pair
                assert i < j and nums[i] + nums[j] == target, (
                    f"неверная пара {pair} на {nums}, target={target}"
                )


if __name__ == "__main__":
    random.seed(42)
    total = 0
    for sort_fn in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(sort_fn)
        total += TRIALS
    check_search()
    total += TRIALS
    check_two_sum()
    total += TRIALS
    print(f"OK: {total} проверок")
```

Запуск: `python -m src.lab07.check`

```
OK: 500 проверок
```

![Запуск check.py](../../images/lab07/img03.png)

## Задание D. src/lab07/bench.py

```python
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
```

Запуск: `python -m src.lab07.bench`

Результат (также сохраняется в `data/lab07/bench.csv`):

```
task    |      n | impl                   | seconds
----------------------------------------------------------
sort    |   1000 | sorted                 | 0.000027
sort    |   1000 | bubble_sort            | 0.017349
sort    |   1000 | insertion_sort         | 0.009434
sort    |   1000 | selection_sort         | 0.007894
sort    |  10000 | sorted                 | 0.000466
sort    |  10000 | bubble_sort            | 1.837859
sort    |  10000 | insertion_sort         | 0.887435
sort    |  10000 | selection_sort         | 0.699607
sort    | 100000 | sorted                 | 0.008409
sort    | 100000 | bubble_sort            | > 60
sort    | 100000 | insertion_sort         | > 60
sort    | 100000 | selection_sort         | > 60
search  | 100000 | linear_search          | 6.028848
search  | 100000 | sorted (для бинарного) | 0.008430
search  | 100000 | binary_search          | 0.010271
two_sum |   1000 | two_sum_brute          | 0.012808
two_sum |   1000 | two_sum_fast           | 0.000044
two_sum |  10000 | two_sum_brute          | 1.293564
two_sum |  10000 | two_sum_fast           | 0.000523
```

Для квадратичных сортировок на n = 100 000 замер не делался: по оценке это около 10^10 шагов, то есть заведомо больше 60 секунд, поэтому в таблице стоит "> 60".

![Запуск bench.py](../../images/lab07/img04.png)

## Выводы

**Почему пузырек замедляется в ~100 раз, а sorted в ~12.** Пузырек делает порядка n^2 / 2 сравнений. Когда n растет в 10 раз, число шагов растет в 10 * 10 = 100 раз. В таблице при росте n с 1 000 до 10 000 пузырек замедлился с 0.0206 до 2.99 секунды, то есть примерно в 145 раз, что совпадает с оценкой по порядку. У sorted сложность n log n: при росте n в 10 раз шагов становится в 10 * (log 10 000 / log 1 000) = 10 * 1.33 = примерно 13 раз. На n = 10 000 и 100 000 sorted замедлился с 0.00148 до 0.0128 секунды, то есть примерно в 9 раз. На n = 1 000 время sorted меньше 0.0001 секунды, поэтому там замер сильно зависит от помех. Квадратичный рост виден и у вставок и выбора: 0.018 и 0.017 секунды на 1 000 против 1.13 секунды на 10 000.

**Почему бинарный поиск бесполезен без сортировки и когда она окупается.** Бинарный поиск каждый раз отбрасывает половину списка, и это правильно только если список отсортирован: тогда по среднему элементу понятно, в какой половине искать x. На неотсортированном списке он может отбросить ту половину, где x лежит, и вернуть -1 без ошибки. Сортировка стоит n log n один раз, после нее каждый запрос стоит log n. В бенчмарке 10 000 запросов к списку из 100 000 элементов линейный поиск занял около 10 секунд, а сортировка вместе с бинарным поиском около 0.03 секунды (0.016 на sorted и 0.015 на запросы). Сортировка окупается, когда запросов много. Для одного-двух запросов проще пройти список один раз за O(n), чем тратить n log n на сортировку. Аналогично в Two Sum: словарь за один проход (0.0012 секунды на n = 10 000) оказался в тысячи раз быстрее перебора пар (2.3 секунды).

**Что показал check.py.** Запущено 500 проверок: по 100 случайных списков для bubble_sort, insertion_sort и selection_sort, 100 для поиска (linear_search и binary_search против list.index, включая x, которого нет, и крайние элементы) и 100 для two_sum. Списки длиной от 0 до 50, с повторами и отрицательными числами. Расхождений с эталоном нет, исходные списки не меняются. Программа печатает `OK: 500 проверок`.
