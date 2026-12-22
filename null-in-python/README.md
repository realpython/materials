# Null in Python: Understanding Python's NoneType Object

This folder provides the code examples for the Real Python tutorial [Null in Python: Understanding Python's NoneType Object](https://realpython.com/null-in-python/).

## Setup

The scripts only use the standard library, so there's nothing to install. The tutorial's code was tested with Python 3.15, and the scripts run on Python 3.10 or later.

The last example in `sentinel_values.py` uses the `sentinel` built-in type, which is new in Python 3.15. The script skips that example on older versions.

## Usage

You can run each script directly by specifying its name:

```sh
$ python <filename>.py
```

Each script collects one part of the tutorial, in the order the tutorial presents it:

| Script | Tutorial section |
| --- | --- |
| [`understanding_none.py`](./understanding_none.py) | Understanding Null in Python |
| [`checking_for_none.py`](./checking_for_none.py) | Checking for Null in Python |
| [`declaring_none.py`](./declaring_none.py) | Declaring Null Variables in Python |
| [`default_parameters.py`](./default_parameters.py) | Using `None` as a Default Parameter |
| [`sentinel_values.py`](./sentinel_values.py) | Using `None` as a Null Value in Python |
| [`none_tracebacks.py`](./none_tracebacks.py) | Deciphering `None` in Tracebacks |
| [`type_hints.py`](./type_hints.py) | Using `None` in Type Hints |
| [`under_the_hood.py`](./under_the_hood.py) | Taking a Look Under the Hood |

## A Note on the Examples

Most of the tutorial's examples are REPL sessions. In the scripts, values that the REPL would echo are passed to `print()`, and examples that raise an exception on purpose catch it and print the error message instead.

Inside a script, `__builtins__` can be a plain dictionary rather than the `builtins` module you see in the REPL, so `under_the_hood.py` imports `builtins` explicitly.
