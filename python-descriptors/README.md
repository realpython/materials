# Python Descriptors: An Introduction

This folder provides the code examples for the Real Python tutorial [Python Descriptors: An Introduction](https://realpython.com/python-descriptors/).

## Setup

The scripts only use the Python standard library, so there's nothing to install. You need Python 3.6 or later because the examples rely on `.__set_name__()`.

## Usage

Run each script on its own, for example:

```console
$ python descriptors.py
accessing the attribute to get the value
42
```

The files follow the order of the tutorial:

| File | Tutorial section |
| --- | --- |
| `descriptors.py` | What Are Python Descriptors? |
| `property_decorator.py`, `property_function.py` | Python Descriptors in Properties |
| `static_method.py`, `class_method.py` | Python Descriptors in Methods and Functions |
| `vehicles.py`, `lookup.py`, `lookup2.py` | How Attributes Are Accessed With the Lookup Chain |
| `descriptors2.py` to `descriptors5.py` | How to Use Python Descriptors Properly |
| `slow_properties.py`, `lazy_properties.py`, `wrong_lazy_properties.py` | Lazy Properties |
| `properties.py`, `properties2.py` | D.R.Y. Code |

`static_method.py` and `class_method.py` only define the pure Python `StaticMethod` and `ClassMethod` descriptors, so running them prints nothing.
