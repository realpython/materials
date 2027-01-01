# Using the len() Function in Python

This folder provides the code examples for the Real Python tutorial [Using the len() Function in Python](https://realpython.com/len-python-function/).

## Setup

You need Python 3.12 or later. The code was tested with Python 3.15. The NumPy and pandas examples need two third-party packages, which you can install into a virtual environment:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run any of the scripts with Python:

```sh
(venv) $ python builtin_sequences.py
```

- `builtin_sequences.py`: Find the length of strings, lists, tuples, and `range` objects.
- `builtin_collections.py`: Count unique items with a set and find the length of a dictionary.
- `invalid_arguments.py`: See the `TypeError` that `len()` raises for numbers, Booleans, iterators, and generators.
- `username.py`: Verify the length of a user input.
- `username_options.py`: End a loop when a list reaches a specific length.
- `empty_sequence.py`: Use `len()` and truthiness to check when a list is empty.
- `last_item.py`: Find the index of the last item in a list.
- `split_list.py`: Split a list into two halves.
- `numpy_arrays.py`: Use `len()` with NumPy arrays of one, two, and three dimensions.
- `pandas_dataframe.py`: Use `len()` with a pandas `DataFrame`.
- `ystring.py`: Define a `YString` class with a custom `.__len__()` method.
- `ystring_demo.py`: Use `len()` and `bool()` with `YString` objects.
