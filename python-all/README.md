# Python's all(): Check Your Iterables for Truthiness

This folder provides the code examples for the Real Python tutorial [Python's all(): Check Your Iterables for Truthiness](https://realpython.com/python-all/).

## Setup

The scripts only use the standard library, so there's nothing to install. You need Python 3.8 or later. The code was tested with Python 3.10 and 3.15.

## Usage

Run any of the scripts from inside this folder:

```sh
$ python all_basics.py
```

- `all_true.py`: Check the truth value of all the items in an iterable with a custom function.
- `all_basics.py`: Use the built-in `all()` and see how it short-circuits.
- `iterable_types.py`: Call `all()` with tuples, ranges, and dictionaries.
- `comprehensions.py`: Combine `all()` with list comprehensions and generator expressions.
- `and_operator.py`: Compare `all()` with the `and` operator.
- `compound_conditions.py`: Improve the readability of long compound conditions.
- `numeric_values.py`: Validate iterables of numeric values.
- `strings.py`: Validate strings and iterables of strings.
- `clean_rows.py`: Remove rows with empty fields from `employees.csv`.
- `comparable_list.py`: Create a list-like class that supports the greater than (`>`) operator.
- `emulated_zip.py`: Partially emulate `zip()`.

In the scripts, values that the REPL would echo are passed to `print()`.
