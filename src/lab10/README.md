# Лабораторная работа 10


## Задание A. `src/lab10/structures.py`

Для стека используется обычный список `list`. Его вершина находится справа. Для очереди используется `deque` (двусторонняя очередь): добавление идёт справа, снятие слева.

| Функции | Что делают | Сложность |
|---|---|---|
| `stack_push(st, item)`, `stack_pop(st)` | Добавляют элемент в конец или снимают последний элемент | `O(1)` в среднем по серии операций |
| `stack_peek(st)`, `stack_is_empty(st)` | Показывают вершину или проверяют, пуст ли стек | `O(1)` |
| `queue_enqueue(q, item)`, `queue_dequeue(q)` | Добавляют элемент справа или снимают первый элемент слева | `O(1)` |
| `queue_peek(q)`, `queue_is_empty(q)` | Показывают первый элемент или проверяют, пуста ли очередь | `O(1)` |
| `is_balanced(s)` | Проверяет порядок скобок в строке за один проход | `O(n)`, где `n` - длина строки |

У пустого стека или очереди просмотр возвращает `None`, а попытка снять элемент вызывает `IndexError` с сообщением. При проверке скобок открывающая скобка кладётся в стек. Закрывающая должна совпасть по типу с верхней открывающей. Например, в `([)]` скобка `)` встречается, когда наверху лежит `[`, поэтому результат равен `False`.

### Исходный код

```python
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
```

## Задание B. `src/lab10/linked_list.py`

`Node` хранит два поля и содержит только конструктор `__init__`. Пустой список представлен значением `None`. Функции вставки, удаления и разворота возвращают голову, поэтому результат сохраняется в `head`.

| Функция | Результат и пример | Сложность |
|---|---|---|
| `ll_from_list(values)` | Из `[10, 20]` собирает `[10] -> [20] -> None` | `O(n)` |
| `ll_to_list(head)` | Из `[10] -> [20] -> None` получает `[10, 20]` | `O(n)` |
| `ll_length(head)` | Для цепочки из значений `10` и `20` возвращает `2` | `O(n)` |
| `ll_prepend(head, value)` | Добавляет `5` перед `10` и `20` | `O(1)` |
| `ll_append(head, value)` | Добавляет `30` за `10` и `20` | `O(n)` |
| `ll_insert(head, idx, value)` | Вставляет `15` по индексу `1` между `10` и `20` | `O(n)` в худшем случае |
| `ll_remove(head, value)` | Из цепочки со значениями `10, 20, 10` удаляет первое `10`. Остаются `20, 10` | `O(n)` в худшем случае |
| `ll_reverse(head)` | Меняет ссылки на месте, превращая порядок `10, 20` в `20, 10` | `O(n)` |
| `ll_repr(head)` | Возвращает строку `[10] -> [20] -> None`, для пустой цепочки - `"None"` | `O(n)` по числу узлов |

Индексы считаются с нуля. Для списка длины `2` вставка возможна по индексам `0`, `1` и `2`. Индекс `3` вызовет `IndexError`. Если значения для удаления нет, `ll_remove` вызывает `ValueError`.

### Исходный код

```python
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
```

## Сценарии демонстрации

Команды выполняются из корня репозитория `python_labs`. Ключ `-m` запускает модуль, а `-i` оставляет открытым интерпретатор Python. Строки после `>>>` вводятся по одной. Для выхода из интерпретатора используется `exit()`.

### Сценарий 1. Стек и скобки

```text
$ python3 -i -m src.lab10.structures
>>> st = []
>>> stack_push(st, 10)
>>> stack_push(st, 20)
>>> stack_peek(st)
20
>>> stack_pop(st), stack_pop(st), stack_is_empty(st)
(20, 10, True)
>>> is_balanced("([]{})"), is_balanced("([)]"), is_balanced("(("), is_balanced("")
(True, False, False, True)
```

![Стек и проверка скобок](../../images/lab10/img01.png)

*Рис. 1. Стек первым отдаёт значение 20. Проверка скобок различает правильные и неправильные последовательности.*

### Сценарий 2. Очередь

```text
$ python3 -i -m src.lab10.structures
>>> q = deque()
>>> queue_enqueue(q, 10)
>>> queue_enqueue(q, 20)
>>> queue_peek(q)
10
>>> queue_dequeue(q), queue_dequeue(q), queue_is_empty(q)
(10, 20, True)
```

![Операции с очередью](../../images/lab10/img02.png)

*Рис. 2. Очередь отдаёт значения в порядке добавления.*

### Сценарий 3. Односвязный список

```text
$ python3 -i -m src.lab10.linked_list
>>> head = ll_from_list([10, 20])
>>> head = ll_prepend(head, 5)
>>> head = ll_append(head, 30)
>>> head = ll_insert(head, 2, 15)
>>> head = ll_remove(head, 5)
>>> ll_to_list(head), ll_length(head)
([10, 15, 20, 30], 4)
>>> print(ll_repr(head))
[10] -> [15] -> [20] -> [30] -> None
>>> head = ll_reverse(head)
>>> print(ll_repr(head))
[30] -> [20] -> [15] -> [10] -> None
```

![Односвязный список до и после разворота](../../images/lab10/img03.png)

*Рис. 3. После разворота значение 30 становится первым.*

## Задание C. `src/lab10/bench.py`

### Исходный код

```python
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
```

### Запуск бенчмарка

```bash
python3 -m src.lab10.bench
```

Модуль `timeit` измеряет время всей серии операций в секундах. Для каждой структуры выполняются серии из `10 000` и `100 000` операций. Последний столбец показывает отношение времени `list` ко времени второй структуры. Если отношение больше единицы, второй вариант быстрее. Время при повторном запуске может отличаться.

![Таблица замеров](../../images/lab10/img04.png)

*Рис. 4. Сравнение времени работы при 10 000 и 100 000 операциях.*

| Файл | Назначение |
|---|---|
| [`data/lab10/bench.csv`](../../data/lab10/bench.csv) | Таблица замеров в формате CSV (Comma-Separated Values, значения, разделённые запятыми). Записывается через `write_csv` из ЛР4 |

### Выводы по замерам

В очереди `list.pop(0)` после удаления первого элемента сдвигает оставшиеся. Например, при удалении из `[10, 20, 30]` сдвигаются `20` и `30`. Одно удаление занимает `O(n)` в худшем случае, а вся серия из `n` удалений - `O(n*n)`. У `deque.popleft()` сдвига всех элементов нет, поэтому одно удаление занимает `O(1)`, а серия - `O(n)`. В обоих замерах `deque` справился быстрее.

При `list.insert(0, x)` все существующие элементы сдвигаются вправо. При `ll_prepend` новый узел просто ссылается на прежнюю голову, поэтому одна вставка занимает `O(1)) независимо от длины списка. В замерах `ll_prepend` был быстрее при обоих размерах. Серия вставок в связный список занимает `O(n)`, а серия вставок в начало `list` - `O(n*n)`.
