# Understanding the Python Traceback

This folder provides the code examples for the Real Python tutorial [Understanding the Python Traceback](https://realpython.com/python-traceback/).

Most of the scripts raise an exception on purpose. That's the point: run them and read the traceback that Python prints.

## Setup

The scripts in this folder were tested with Python 3.15, and the tracebacks shown in the tutorial come from that version. Older versions print the same structure with fewer hints. The `urlcaller` scripts need the `requests` library, which you can install into a virtual environment:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

- `example.py` misspells a parameter name and raises a `NameError`.
- `greetings.py` holds the `who_to_greet()`, `greet()`, and `greet_many()` functions. It runs without errors because nothing calls them.
- `greetings_keyword.py` adds a `greet()` call with a misspelled keyword argument and raises a `TypeError`.
- `example_import.py` imports `greet()` from `greetings.py` and calls it with an integer, which raises a `TypeError` inside `greet()`.
- `greetings_many.py` adds a `greet_many()` call that raises a `TypeError` while handling another `TypeError`, so you see two chained tracebacks.
- `urlcaller.py` fetches a URL that you pass on the command line and raises a `ConnectionError` if the host doesn't exist.
- `urlcaller_try.py` catches the `ConnectionError` and prints `-1 Connection Error` instead.
- `urlcaller_logging.py` also logs the traceback with `logger.exception()` before printing.

For example:

```sh
$ python example.py
Traceback (most recent call last):
  ...
NameError: name 'someon' is not defined. Did you mean: 'someone'?

$ python urlcaller_try.py http://thisurlprobablydoesntexist.com
-1 Connection Error

$ python urlcaller_logging.py http://thisurlprobablydoesntexist.com 2> my-logs.log
-1 Connection Error
```
