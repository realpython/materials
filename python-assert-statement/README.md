# Python's assert: Debug and Test Your Code Like a Pro

This folder provides the code examples for the Real Python tutorial [Python's assert: Debug and Test Your Code Like a Pro](https://realpython.com/python-assert-statement/).

## Setup

The code runs on Python 3.10 or later. Only `test_samples.py` needs a third-party package, pytest, which you can install into a virtual environment:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run any script in normal mode, and then run it again with the `-O` option to disable its assertions:

```console
$ python demo.py
$ python -O demo.py
```

- `assertion_formats.py`: Common assertion formats and assertion messages
- `get_response.py`: An assertion that documents a precondition
- `circle.py`: A `Circle` class that relies on an assertion to catch a bug
- `circle_property.py`: A `Circle` class that validates its radius with a property
- `demo.py`: The value of `__debug__` in normal and optimized mode
- `store_development.py` and `store_production.py`: Data validation with `assert` and with a conditional. The tutorial calls both versions `store.py`.
- `square_bad_practice.py` and `square_best_practice.py`: Error handling with `assert` and with a `ValueError`
- `side_effects.py`: Assertions that modify a list by accident

In normal mode, `get_response.py`, `circle.py`, and `store_development.py` end with an `AssertionError` on purpose. `circle_property.py` and `store_production.py` end with a `ValueError` in both modes.

Use pytest in normal mode to run the sample tests. The last test fails on purpose:

```console
(venv) $ pytest test_samples.py
```
