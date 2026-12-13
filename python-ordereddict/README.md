# OrderedDict vs dict in Python: The Right Tool for the Job

This folder provides the code examples for the Real Python tutorial [OrderedDict vs dict in Python: The Right Tool for the Job](https://realpython.com/python-ordereddict/).

## Setup

You need Python 3.9 or later. The examples only use the standard library, so there's nothing to install.

## Usage

Run any of the scripts from this folder:

```sh
$ python creating.py
$ python unique_features.py
$ python operators.py
$ python time_testing.py
$ python memory_testing.py
$ python queue_demo.py
```

- `creating.py` creates, updates, and iterates over `OrderedDict` objects.
- `unique_features.py` shows `.move_to_end()`, the enhanced `.popitem()`, order-aware equality, and the `.__dict__` attribute.
- `operators.py` uses the merge (`|`) and update (`|=`) operators.
- `time_testing.py` compares the speed of common operations on `OrderedDict` and `dict`.
- `memory_testing.py` compares the memory footprint of `OrderedDict` and `dict`.
- `queue.py` implements a dictionary-based queue, and `queue_demo.py` uses it.

Starting with Python 3.12, an `OrderedDict` prints with dictionary formatting, such as `OrderedDict({'one': 1, 'two': 2})`, instead of the list of tuples shown in the tutorial.
