"""Стек, очередь и проверка скобок."""

from collections import deque
from typing import Any


def stack_push(st: list, item: Any) -> None:
    """Добавить элемент на вершину стека.

    Аргументы:
        st: стек в виде обычного списка.
        item: добавляемое значение любого типа.

    Вывод:
        None. Элемент добавляется в переданный список.

    Асимптотика:
        O(1)
    """
    st.append(item)


def stack_pop(st: list) -> Any:
    """Снять верхний элемент стека.

    Аргументы:
        st: стек в виде обычного списка.

    Вывод:
        Элемент, снятый с конца списка.

    Ошибки:
        IndexError: если стек пуст.

    Асимптотика:
        O(1)
    """
    if stack_is_empty(st):
        raise IndexError("Нельзя снять элемент: стек пуст")
    return st.pop()


def stack_peek(st: list) -> Any | None:
    """Посмотреть верхний элемент стека без удаления.

    Аргументы:
        st: стек в виде обычного списка.

    Вывод:
        Последний элемент списка или None, если список пуст.

    Асимптотика:
        O(1)
    """
    if stack_is_empty(st):
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    """Проверить, пуст ли стек.

    Аргументы:
        st: стек в виде обычного списка.

    Вывод:
        True для пустого стека, иначе False.

    Асимптотика:
        O(1)
    """
    return not st


def queue_enqueue(q: deque, item: Any) -> None:
    """Добавить элемент в конец очереди.

    Аргументы:
        q: очередь в виде deque.
        item: добавляемое значение любого типа.

    Вывод:
        None. Элемент добавляется в переданную очередь справа.

    Асимптотика:
        O(1)
    """
    q.append(item)


def queue_dequeue(q: deque) -> Any:
    """Снять первый элемент очереди.

    Аргументы:
        q: очередь в виде deque.

    Вывод:
        Элемент, снятый с левого края очереди.

    Ошибки:
        IndexError: если очередь пуста.

    Асимптотика:
        O(1)
    """
    if queue_is_empty(q):
        raise IndexError("Нельзя снять элемент: очередь пуста")
    return q.popleft()


def queue_peek(q: deque) -> Any | None:
    """Посмотреть первый элемент очереди без удаления.

    Аргументы:
        q: очередь в виде deque.

    Вывод:
        Первый элемент очереди или None, если очередь пуста.

    Асимптотика:
        O(1)
    """
    if queue_is_empty(q):
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    """Проверить, пуста ли очередь.

    Аргументы:
        q: очередь в виде deque.

    Вывод:
        True для пустой очереди, иначе False.

    Асимптотика:
        O(1)
    """
    return not q


def is_balanced(s: str) -> bool:
    """Проверить порядок скобок (), [], {}, игнорируя остальные символы.

    Аргументы:
        s: проверяемая строка.

    Вывод:
        True, если все скобки закрываются в правильном порядке.
        Для неверной последовательности возвращает False.

    Асимптотика:
        O(n)
    """
    st = []
    pairs = {")": "(", "]": "[", "}": "{"}

    for char in s:
        if char in "([{":
            stack_push(st, char)
        elif char in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[char]:
                return False

    return stack_is_empty(st)
