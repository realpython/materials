# Python Booleans: Use Truth Values in Your Code

This folder provides the code examples for the Real Python tutorial [Python Booleans: Use Truth Values in Your Code](https://realpython.com/python-boolean/).

## Setup

All scripts except `numpy_arrays.py` use only the Python standard library, and you need Python 3.6 or later to run them.

The NumPy example needs NumPy. Create and activate a virtual environment, then install the pinned dependency:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script covers one part of the tutorial:

- `boolean_type.py`: The Python Boolean type, Booleans as keywords and as numbers
- `boolean_operators.py`: The `not`, `and`, and `or` operators and short-circuit evaluation
- `comparison_operators.py`: Equality, order comparisons, `is`, `in`, and chained comparisons
- `boolean_testing.py`: Truthiness of `None`, numbers, sequences, and custom objects, plus `all()` and `any()`
- `numpy_arrays.py`: How NumPy arrays behave in a Boolean context

Run any of them with Python:

```sh
$ python boolean_type.py
```
