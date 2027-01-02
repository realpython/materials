# How to Convert a Python String to int

This folder contains the sample code for the Real Python tutorial [How to Convert a Python String to int](https://realpython.com/convert-python-string-to-int/).

## Setup

The scripts only use the Python standard library, so there's nothing to install. You need Python 3.6 or later.

## Usage

Each script mirrors one section of the tutorial. Run them from this folder:

```sh
$ python representing_integers.py
$ python string_to_int.py
$ python handling_invalid_strings.py
$ python int_to_string.py
```

- [`representing_integers.py`](representing_integers.py) shows how `str` and `int` can hold the same integer, with and without a base prefix.
- [`string_to_int.py`](string_to_int.py) converts strings to integers with `int()`, including the `base` argument.
- [`handling_invalid_strings.py`](handling_invalid_strings.py) cleans up strings that `int()` can't parse and catches the `ValueError` when it can't.
- [`int_to_string.py`](int_to_string.py) turns integers back into strings in different number systems.

## About the Author

Alex Ronquillo - Real Python

## License

Distributed under the MIT license. See `LICENSE` for more information.
