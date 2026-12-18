# How to Use Python Lambda Functions

This folder provides the code examples for the Real Python tutorial [How to Use Python Lambda Functions](https://realpython.com/python-lambda/).

## Setup

The examples run on Python 3.6 or later and were tested with Python 3.15. Create and activate a virtual environment, then install the tools used in the testing and style sections:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run any script with Python, for example:

```console
(venv) $ python decorators.py
(venv) $ python closures.py
(venv) $ python evaluation_time.py
```

- `decorators.py`: decorating a regular function and a lambda
- `trace.py`: a `trace()` decorator applied to a function, a lambda, and `map()`
- `closures.py`: closures built with an inner function and with a lambda
- `evaluation_time.py`: late binding of loop variables and how to fix it
- `lambda_unittest.py`: testing a lambda with `unittest` (one test fails on purpose)
- `lambda_doctest.py`: testing a lambda with `doctest` (one example fails on purpose)
- `car.py`: a class that uses lambdas as methods, which `flake8 car.py` flags with E731
- `tk_reverse.py`: a Tkinter button whose callback is a lambda (needs a display)
- `token_context_manager.py`: monkey patching `secrets.token_hex()` with a context manager
- `test_token.py`: the same test with pytest's `monkeypatch` fixture, run with `pytest test_token.py -v`
