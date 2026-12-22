import re
from typing import Any


def returns_none() -> None:
    pass


def find_goodbye(text: str) -> re.Match | None:
    return re.match(r"Goodbye", text)


def good_function(new_elem: Any, starter_list: list | None = None) -> list:
    if starter_list is None:
        starter_list = []
    starter_list.append(new_elem)
    return starter_list


print(returns_none())
print(find_goodbye("Hello, World!"))
print(find_goodbye("Goodbye, World!"))
print(good_function("a"))
print(good_function("b", ["a"]))
