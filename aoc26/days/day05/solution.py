import re
from typing import Callable


def button_func_factory(button: str) -> Callable[[int], int]:
    def cap_number(f: Callable[[int], int]):
        def capped(n: int) -> int:
            value = f(n)
            return value if value <= 9999 else n

        return capped

    if button == "[oct]":

        def f(n: int) -> int:
            return int(oct(n)[2:])

    elif button == "[bksp]":

        def f(n: int) -> int:
            try:
                return int(str(n)[:-1])
            except ValueError:
                return 0

    elif m := re.match(r"\[(\d)\]", button):

        def f(n: int) -> int:
            return int(str(n) + m.group(1).lstrip("0"))

    elif m := re.match(r"\[\*(\d)\]", button):

        def f(n: int) -> int:
            return n * int(m.group(1))

    elif m := re.match(r"\[/(\d)\]", button):

        def f(n: int) -> int:
            return n // int(m.group(1))

    elif m := re.match(r"\[(\d)->(\d)\]", button):

        def f(n: int) -> int:
            return int(str(n).replace(m.group(1), m.group(2)))

    return cap_number(f)


def part1(data: str):
    button_funcs = [button_func_factory(button) for button in data.split()]
    value_set = set()
    for f1 in button_funcs:
        value1 = f1(0)
        value_set.add(value1)
        for f2 in button_funcs:
            value2 = f2(value1)
            value_set.add(value2)
            for f3 in button_funcs:
                value3 = f3(value2)
                value_set.add(value3)
    return sum(value_set)


def part2(data: str):
    button_funcs = [button_func_factory(button) for button in data.split()]
    value_set = set([0])
    while True:
        new_set = value_set.copy()
        for f in button_funcs:
            for v in value_set:
                new_set.add(f(v))
        if new_set == value_set:
            break
        value_set = new_set
    return sum(value_set)
