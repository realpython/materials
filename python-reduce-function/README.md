# Python's reduce(): From Functional to Pythonic Style

This folder provides the code examples for the Real Python tutorial [Python's reduce(): From Functional to Pythonic Style](https://realpython.com/python-reduce-function/).

## Setup

The examples use only the Python standard library, so you don't need to install any packages. You need Python 3.8 or later. The code was tested with Python 3.15. Passing `initial` to `reduce()` as a keyword argument, which `reduce_basics.py` demonstrates, requires Python 3.14 or later.

## Usage

Run any of the scripts with Python:

```sh
$ python reduce_basics.py
```

- `reduce_equivalent.py`: The pure-Python function that the documentation gives as roughly equivalent to `reduce()`.
- `reduce_basics.py`: Call `reduce()` with a two-argument function, with and without an `initial` value, and on an empty iterable.
- `sum_values.py`: Sum numbers with a `for` loop, `reduce()`, and `sum()`.
- `multiply_values.py`: Multiply numbers with a `for` loop, `reduce()`, and `math.prod()`.
- `min_max.py`: Find the minimum and maximum with a `for` loop, `reduce()`, and `min()` and `max()`.
- `all_true.py`: Check if all values are true with a `for` loop, `reduce()`, and `all()`.
- `any_true.py`: Check if any value is true with a `for` loop, `reduce()`, and `any()`.
- `accumulate_vs_reduce.py`: Compare `itertools.accumulate()` with `reduce()`.
- `performance.py`: Time `reduce()` against `sum()` with `timeit`.
- `readability.py`: Sum the even numbers in an iterable with `reduce()` and with `sum()` plus a generator expression.
