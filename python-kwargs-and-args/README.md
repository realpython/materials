# Python args and kwargs: Demystified

This folder contains the sample code for the Real Python tutorial [Python args and kwargs: Demystified](https://realpython.com/python-kwargs-and-args/). Each script matches one example in the tutorial and carries the same filename.

## Setup

No special setup is required. The scripts only use the Python standard library and run on Python 3.6 or later. They were tested with Python 3.15.

## Usage

Run any script with your Python interpreter:

```sh
$ python sum_integers_args.py
6
```

Two scripts fail on purpose, because the tutorial uses their tracebacks to explain a concept:

- `change_tuple.py` raises a `TypeError` to show that tuples are immutable.
- `wrong_unpacking_call.py` raises a `TypeError` because it unpacks four items into a function that takes three arguments.

The tutorial's `wrong_function_definition.py` example isn't included, because it's a `SyntaxError` demonstration and can't be parsed by the code checkers used in this repository. You can reproduce it by placing `**kwargs` before `*args` in a function definition.
