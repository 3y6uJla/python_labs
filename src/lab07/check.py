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
