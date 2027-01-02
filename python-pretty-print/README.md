# Prettify Your Data Structures With Pretty Print in Python

This folder contains the sample code for the Real Python tutorial [Prettify Your Data Structures With Pretty Print in Python](https://realpython.com/python-pretty-print/).

## Setup

You need Python 3.10.1 or later. The scripts only use the standard library, so there's nothing to install.

All scripts except `recursive_data.py` fetch mock user data from [{JSON} Placeholder](https://jsonplaceholder.typicode.com/), so you need an internet connection to run them.

## Usage

Run any script from inside this folder:

```console
$ python working_with_pprint.py
```

- `example_data.py` fetches the mock users that the other scripts print.
- `working_with_pprint.py` compares `print()`, `pprint()`, and `pp()`.
- `optional_parameters.py` shows `depth`, `indent`, `width`, `compact`, `stream`, `sort_dicts`, and `underscore_numbers`. It also creates an `output.txt` file.
- `custom_printer.py` creates a `PrettyPrinter` object with custom defaults.
- `pretty_string.py` changes the string returned by `pformat()` before printing it.
- `recursive_data.py` prints a recursive data structure.
