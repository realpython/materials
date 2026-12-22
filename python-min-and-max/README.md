# Python's min() and max(): Find Smallest and Largest Values

This folder provides the code examples for the Real Python tutorial [Python's min() and max(): Find Smallest and Largest Values](https://realpython.com/python-min-and-max/).

## Setup

The scripts only use the standard library, so there's nothing to install. The tutorial's code was tested with Python 3.13.

## Usage

You can run each script directly by specifying its name:

```sh
$ python <filename>.py
```

Each script collects one section of the tutorial, in the order the tutorial presents it:

| Script | Tutorial section |
| --- | --- |
| [`getting_started.py`](./getting_started.py) | Getting Started With Python's `min()` and `max()` Functions |
| [`strings.py`](./strings.py) | Using `min()` and `max()` With Strings and Iterables of Strings |
| [`dictionaries.py`](./dictionaries.py) | Processing Dictionaries With `min()` and `max()` |
| [`key_and_default.py`](./key_and_default.py) | Tweaking the Standard Behavior of `min()` and `max()` With `key` and `default` |
| [`comprehensions.py`](./comprehensions.py) | Using `min()` and `max()` With Comprehensions and Generator Expressions |
| [`practical_examples.py`](./practical_examples.py) | Putting Python's `min()` and `max()` Into Action |
| [`person.py`](./person.py), [`comparison_methods.py`](./comparison_methods.py) | Exploring the Role of `.__lt__()` and `.__gt__()` in `min()` and `max()` |
| [`find_min_max.py`](./find_min_max.py) | Understanding the Code Behind `min()` and `max()` |
| [`min_max.py`](./min_max.py) | Emulating Python's `min()` and `max()` |

You can also import the custom functions from `min_max.py` in a REPL session:

```pycon
>>> from min_max import custom_max, custom_min

>>> custom_min([3, 5, 9, 1, -5])
-5

>>> custom_max(["20", "3", "35", "7"], key=int)
'35'
```

## A Note on the Examples

Most of the tutorial's examples are REPL sessions. In the scripts, values that the REPL would echo are passed to `print()`, and strings are printed with `repr()` so that the output matches the quoted form the REPL shows. Examples that raise an exception on purpose catch it and print the error message instead. The timings in `practical_examples.py` depend on your computer, so they'll differ from the ones in the tutorial.
