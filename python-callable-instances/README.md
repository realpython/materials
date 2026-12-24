# Python Callables: Make Objects Callable With .__call__()

This folder provides the code examples for the Real Python tutorial [Python Callables: Make Objects Callable With `.__call__()`](https://realpython.com/python-callable-instances/).

## Setup

You need Python 3.10 or later. Create and activate a virtual environment, then install the dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Only `serializing.py` needs the third-party PyYAML library. The other files use just the standard library.

## Usage

Run `gui.py` directly, or start a REPL session in this folder and import the classes from the other files:

```pycon
>>> from counter import Counter
>>> counter = Counter()
>>> counter()
>>> counter.count
1
```

The `timing.py` file contains the final version of `ExecutionTimer`, which takes a `repetitions` argument. The first version from the tutorial is commented out at the top of the file.
