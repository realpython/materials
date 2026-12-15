# pytest Tutorial: Effective Python Testing

This folder provides the code examples for the Real Python tutorial [pytest Tutorial: Effective Python Testing](https://realpython.com/pytest-python-testing/).

## Setup

Create and activate a virtual environment, then install the pinned requirements:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code requires Python 3.10 or later.

## Usage

Run the whole suite from this folder:

```sh
(venv) $ pytest
```

Two tests fail on purpose: `test_always_fails()` in `test_with_pytest.py` and `test_with_unittest.py` show how `pytest` reports a failure. You can also run the `unittest` example on its own:

```sh
(venv) $ python -m unittest test_with_unittest
```

The files map to the tutorial's sections:

- `test_with_unittest.py` and `test_with_pytest.py`: the same two tests written with `unittest` and with `pytest`
- `test_assert_examples.py`: plain `assert` statements as tests
- `fixture_demo.py`: a minimal fixture (run it with `pytest fixture_demo.py`)
- `format_data.py` and `test_format_data.py`: the `example_people_data` fixture shared by two tests
- `conftest.py`: an `autouse` fixture that blocks `requests.get()` calls during the tests
- `palindrome.py`, `test_palindrome.py`, `test_palindrome_parametrized.py`, and `test_palindrome_combined.py`: the palindrome tests before and after parametrization

To see the slowest tests, add a durations report:

```sh
(venv) $ pytest --durations=5
```
