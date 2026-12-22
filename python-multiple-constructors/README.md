# Providing Multiple Constructors in Your Python Classes

This folder provides the code examples for the Real Python tutorial [Providing Multiple Constructors in Your Python Classes](https://realpython.com/python-multiple-constructors/).

## Setup

The examples only use the Python standard library, so you don't need to install anything beyond Python 3.10 or later. The code was tested with Python 3.15.

## Usage

Each module mirrors a code example from the tutorial. Import the classes in an interactive session, as the tutorial does:

```sh
$ python
>>> from circle import Circle
>>> Circle.from_diameter(84)
Circle(radius=42.0)
```

Every module also runs a short demo when you execute it directly:

```sh
$ python circle.py
```

| Module | Tutorial section |
| --- | --- |
| `greet.py` | Defining Multiple Class Constructors |
| `power.py` | Using Optional Argument Values in `.__init__()` |
| `person_isinstance.py` | Checking Argument Types in `.__init__()` |
| `class_method.py` | Providing Multiple Constructors With `@classmethod` in Python |
| `circle.py` | Constructing a Circle From Its Diameter |
| `point.py` | Building a Polar Point From Cartesian Coordinates |
| `stdlib_constructors.py` | Exploring Multiple Constructors in Existing Python Classes |
| `demo.py` | A Demo Example of a Single-Dispatch Method |
| `person.py` | A Real-World Example of a Single-Dispatch Method |

The ages that `person.py` prints depend on the current date, and dates built from a timestamp can shift by a day depending on your time zone.
