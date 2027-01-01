# Python's raise: Effectively Raising Exceptions in Your Code

This folder provides the code examples for the Real Python tutorial [Python's raise: Effectively Raising Exceptions in Your Code](https://realpython.com/python-raise-exception/).
## Setup

The code requires Python 3.11 or later because `group.py` uses exception groups. Only `api.py` needs a third-party library, `requests`, which you can install into a virtual environment:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Some of the scripts raise an exception on purpose, so you can read the traceback that Python prints:

- `square.py` defines `squared()`, which raises a `TypeError` if the input isn't a list or tuple.
- `grades.py` defines `calculate_average_grade()`, which raises the custom `GradeValueError`.
- `prime.py` defines `is_prime()`, which raises exceptions conditionally.
- `bare.py` logs a `ZeroDivisionError` and reraises it with a bare `raise`.
- `divide.py` chains two exceptions with the `from` clause.
- `divide2.py` defines a `divide()` function that wraps a `ZeroDivisionError` in the custom `MathLibraryError`.
- `api.py` calls the GitHub API and hides the original exception with `from None` if the request fails.
- `group.py` raises exception groups and handles them with `except*` and `except`.

To try the functions in `square.py`, `grades.py`, `prime.py`, and `divide2.py`, import them in a REPL session that you start from this folder:

```pycon
>>> from grades import calculate_average_grade

>>> calculate_average_grade([98, 95, 100])
97.67
```
