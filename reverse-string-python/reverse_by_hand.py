import sys
from functools import reduce


def reversed_string_for_loop(text):
    result = ""
    for char in text:
        result = char + result
    return result


def reversed_string_while_loop(text):
    result = ""
    index = len(text) - 1
    while index >= 0:
        result += text[index]
        index -= 1
    return result


def reversed_string_recursive(text):
    if len(text) == 1:
        return text
    return reversed_string_recursive(text[1:]) + text[:1]


def reversed_string_reduce(text):
    return reduce(lambda a, b: b + a, text)


if __name__ == "__main__":
    print(reversed_string_for_loop("Hello, World!"))
    print(reversed_string_while_loop("Hello, World!"))
    print(reversed_string_recursive("Hello, World!"))
    print(reversed_string_reduce("Hello, World!"))

    # A long string hits the default recursion limit
    print(sys.getrecursionlimit())
    very_long_greeting = "Hello, World!" * 1_000
    try:
        reversed_string_recursive(very_long_greeting)
    except RecursionError as error:
        print(f"RecursionError: {error}")
