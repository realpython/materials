# Reverse Strings in Python: reversed(), Slicing, and More

This folder provides the code examples for the Real Python tutorial [Reverse Strings in Python: `reversed()`, Slicing, and More](https://realpython.com/reverse-string-python/).

## Setup

The examples use only Python's standard library, so you don't need to install any third-party packages. They were tested with Python 3.15.

## Usage

Each script covers one section of the tutorial. Run any of them with Python:

```sh
$ python reverse_core_tools.py
$ python reverse_by_hand.py
$ python iterate_reversed.py
$ python reversible_string.py
$ python sort_reversed.py
```

- `reverse_core_tools.py` builds reversed strings with the slicing operator, `slice()`, and `reversed()` with `.join()`.
- `reverse_by_hand.py` reverses strings with a `for` loop, a `while` loop, recursion, and `reduce()`.
- `iterate_reversed.py` iterates over a string in reverse order with `reversed()` and the slicing operator.
- `reversible_string.py` defines `ReversibleString`, a `UserString` subclass with a `.reverse()` method.
- `sort_reversed.py` sorts the characters of a string in reverse order with `sorted()`.
