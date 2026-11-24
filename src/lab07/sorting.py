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
