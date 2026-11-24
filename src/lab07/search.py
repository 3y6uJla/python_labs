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
