# Using the Python defaultdict Type for Handling Missing Keys

This folder provides the code examples for the Real Python tutorial [Using the Python defaultdict Type for Handling Missing Keys](https://realpython.com/python-defaultdict/).

## Setup

You need Python 3.9 or later. The examples only use the standard library, so there's nothing to install. They were tested on Python 3.15.

## Usage

Run any of the scripts from this folder:

```sh
$ python missing_keys.py
$ python defaultdict_basics.py
$ python grouping.py
$ python counting.py
$ python incomes.py
$ python exec_time.py
$ python emulating_defaultdict.py
$ python factory_arguments.py
```

- `missing_keys.py` handles missing keys in a regular dictionary with `.setdefault()`, `.get()`, the `key in dict` idiom, and a `try` ... `except` block.
- `defaultdict_basics.py` creates a `defaultdict`, compares it with `dict`, and shows how `.default_factory` works.
- `grouping.py` groups employees by department with `list` and `set` as the default factory, and with `dict.setdefault()`.
- `counting.py` counts employees per department and letters in a word with `defaultdict(int)` and with `Counter`.
- `incomes.py` accumulates the income per product with `defaultdict(float)`.
- `exec_time.py` compares the execution time of grouping items with `dict.setdefault()` and with a `defaultdict`.
- `my_dd.py` emulates `defaultdict` by subclassing `collections.UserDict`, and `emulating_defaultdict.py` tries it out and shows the pitfalls of subclassing `dict` directly.
- `factory_arguments.py` passes arguments to `.default_factory` with `lambda` and `functools.partial()`.

The timing results in `exec_time.py` depend on your hardware. The `'__module__'` entry in the output of `defaultdict_basics.py` only appears on Python 3.12 or later.
