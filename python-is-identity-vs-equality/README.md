# Python != Is Not is not: Comparing Objects in Python

This folder provides the code examples for the Real Python tutorial [Python != Is Not is not: Comparing Objects in Python](https://realpython.com/python-is-identity-vs-equality/).

## Setup

The scripts only use Python's standard library, so there's nothing to install. They run on Python 3.8 or later. The tutorial was tested with Python 3.15.

## Usage

Run each script with your Python interpreter:

```console
$ python identity.py
$ python aliasing.py
$ python default_equality.py
$ python custom_equality.py
$ python silly_string.py
```

- `identity.py` compares object identities with `is` and `id()`, and shows how CPython interns small integers and how `sys.intern()` interns strings.
- `aliasing.py` shows how two variables can point to the same list, and how a copy is equal but not identical.
- `default_equality.py` shows that `==` falls back to comparing identities when a class doesn't define `.__eq__()`.
- `custom_equality.py` defines `.__eq__()` to compare `Dog` instances by name.
- `silly_string.py` defines a `SillyString` class whose `.__eq__()` compares lengths.

The tutorial types its examples into the REPL one line at a time. In a script, Python compiles all lines together and reuses one object for identical constants, so `identity.py` builds its numbers and strings at run time to show the same behavior that you see in the REPL.
