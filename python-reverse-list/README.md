# Reverse Python Lists: Beyond .reverse() and reversed()

This folder provides the code examples for the Real Python tutorial [Reverse Python Lists: Beyond `.reverse()` and `reversed()`](https://realpython.com/python-reverse-list/).

## Setup

The examples use only Python's standard library, so you don't need to install any third-party packages. They were tested with Python 3.15.

## Usage

Each script covers one section of the tutorial. Run any of them with Python:

```sh
$ python reverse_in_place.py
$ python reversed_copies.py
$ python reverse_by_hand.py
$ python iterate_reversed.py
$ python float_range.py
$ python sort_reversed.py
```

- `reverse_in_place.py` reverses lists in place with `.reverse()` and with loops that swap or move items.
- `reversed_copies.py` creates reversed copies with `reversed()`, the slicing operator, and `slice()`.
- `reverse_by_hand.py` builds reversed lists with a loop, recursion, and a list comprehension.
- `iterate_reversed.py` iterates over lists in reverse order.
- `float_range.py` defines `FloatRange`, a class that supports reverse iteration through `.__reversed__()`.
- `sort_reversed.py` sorts lists in reverse order with `.sort()` and `sorted()`.
