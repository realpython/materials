# PyPy: Faster Python With Minimal Effort

This folder provides the code examples for the Real Python tutorial [PyPy: Faster Python With Minimal Effort](https://realpython.com/pypy-faster-python/).

## Setup

The scripts only use the standard library, so there's nothing to install. You need CPython 3.6 or later and a [PyPy](https://pypy.org/download.html) build to compare the two.

## Usage

Run the nested-loop benchmark with CPython and then with PyPy:

```console
$ python script.py
$ pypy3 script.py
```

Compare the startup overhead of both interpreters on a short-running script:

```console
$ python startup_overhead.py
$ pypy3 startup_overhead.py
```

The `reference_cycle.py` script creates an object that references itself, which reference counting alone can't free:

```console
$ python reference_cycle.py
```
