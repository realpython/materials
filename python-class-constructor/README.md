# Python Class Constructors: Control Your Object Instantiation

This folder provides the code examples for the Real Python tutorial [Python Class Constructors: Control Your Object Instantiation](https://realpython.com/python-class-constructor/).

## Setup

The examples only use the Python standard library, so you don't need to install anything beyond Python 3.11 or later. The code was tested with Python 3.15.

## Usage

Each module mirrors a code example from the tutorial. Import the classes in an interactive session, as the tutorial does:

```sh
$ python
>>> from point import Point
>>> point = Point(21, 42)
1. Create a new instance of Point.
2. Initialize the new instance of Point.
```

Some modules also run a short demo when you execute them directly:

```sh
$ python rectangle.py
$ python employee.py
$ python some_class.py
$ python distance.py
$ python singleton.py
```

| Module | Tutorial section |
| --- | --- |
| `point.py` | Understanding Python's Instantiation Process |
| `ab_classes.py` | Understanding Python's Instantiation Process |
| `rectangle.py` | Providing Custom Object Initializers |
| `employee.py` | Providing Custom Object Initializers |
| `greet.py` | Building Flexible Object Initializers |
| `some_class.py` | Providing Custom Object Creators |
| `distance.py` | Subclassing Immutable Built-in Types |
| `pets.py` | Returning Instances of a Different Class |
| `singleton.py` | Allowing Only a Single Instance in Your Classes |
| `named_tuple.py` | Partially Emulating `collections.namedtuple` |
