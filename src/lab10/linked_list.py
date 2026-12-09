"""Узел и операции над односвязным списком."""

from typing import Any


class Node:
    """Узел со значением и ссылкой на следующий узел."""

    def __init__(self, value: Any, next=None):
        """Сохранить значение и ссылку на следующий узел.

        Аргументы:
            value: значение узла любого типа.
            next: следующий узел или None, если его нет.

        Вывод:
            None. Конструктор заполняет поля созданного узла.

        Асимптотика:
            O(1)
        """
        self.value = value
        self.next = next


def ll_from_list(values: list) -> Node | None:
    """Собрать односвязный список из обычного списка.

    Аргументы:
        values: обычный список исходных значений.

    Вывод:
        Первый узел новой цепочки или None, если values пуст.

    Асимптотика:
        O(n)
    """
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head


def ll_to_list(head: Node | None) -> list:
    """Собрать значения узлов в обычный список.

    Аргументы:
        head: первый узел цепочки или None.

    Вывод:
        Список значений от головы до конца. Для пустой цепочки - [].

    Асимптотика:
        O(n)
    """
    values = []
    cur = head
    while cur is not None:
        values.append(cur.value)
        cur = cur.next
    return values


def ll_length(head: Node | None) -> int:
    """Посчитать узлы в цепочке.

    Аргументы:
        head: первый узел цепочки или None.

    Вывод:
        Число узлов. Для пустой цепочки - 0.

    Асимптотика:
        O(n)
    """
    length = 0
    cur = head
    while cur is not None:
        length += 1
        cur = cur.next
    return length


def ll_prepend(head: Node | None, value: Any) -> Node:
    """Вставить узел в начало цепочки.

    Аргументы:
        head: первый узел цепочки или None.
        value: добавляемое значение любого типа.

    Вывод:
        Новый первый узел, который ссылается на прежнюю голову.

    Асимптотика:
        O(1)
    """
    return Node(value, head)


def ll_append(head: Node | None, value: Any) -> Node:
    """Добавить узел в конец цепочки.

    Аргументы:
        head: первый узел цепочки или None.
        value: добавляемое значение любого типа.

    Вывод:
        Прежнюю голову. Для пустой цепочки - созданный узел.

    Асимптотика:
        O(n)
    """
    if head is None:
        return Node(value)

    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = Node(value)
    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    """Вставить узел по индексу.

    Аргументы:
        head: первый узел цепочки или None.
        idx: целый индекс вставки от 0 до длины цепочки включительно.
        value: добавляемое значение любого типа.

    Вывод:
        Голову цепочки. При вставке по индексу 0 - новый узел.

    Ошибки:
        IndexError: если целый индекс меньше 0 или больше длины цепочки.

    Асимптотика:
        O(n)
    """
    if idx < 0:
        raise IndexError("Индекс вставки вне границ списка")
    if idx == 0:
        return ll_prepend(head, value)

    prev = head
    for _ in range(idx - 1):
        if prev is None:
            raise IndexError("Индекс вставки вне границ списка")
        prev = prev.next
    if prev is None:
        raise IndexError("Индекс вставки вне границ списка")

    prev.next = Node(value, prev.next)
    return head


def ll_remove(head: Node | None, value: Any) -> Node | None:
    """Удалить первый узел с заданным значением.

    Аргументы:
        head: первый узел цепочки или None.
        value: искомое значение. Для поиска используется сравнение ==.

    Вывод:
        Голову после удаления. Если удалён единственный узел, возвращает None.

    Ошибки:
        ValueError: если значение отсутствует, в том числе в пустой цепочке.

    Асимптотика:
        O(n)
    """
    prev = None
    cur = head
    while cur is not None:
        if cur.value == value:
            if prev is None:
                return cur.next
            prev.next = cur.next
            return head
        prev = cur
        cur = cur.next
    raise ValueError("Значение не найдено в списке")


def ll_reverse(head: Node | None) -> Node | None:
    """Развернуть цепочку на месте.

    Аргументы:
        head: первый узел цепочки или None.

    Вывод:
        Бывший последний узел как новую голову. Для пустой цепочки - None.

    Асимптотика:
        O(n)
    """
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    """Собрать строковое представление цепочки.

    Аргументы:
        head: первый узел цепочки или None.

    Вывод:
        Строку вида "[1] -> [2] -> None". Для пустой цепочки - строку "None".

    Асимптотика:
        O(n)
    """
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)
