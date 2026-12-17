# A Python Guide to the Fibonacci Sequence

This folder provides the code examples for the Real Python tutorial [A Python Guide to the Fibonacci Sequence](https://realpython.com/fibonacci-sequence-python/).

## Setup

The code requires Python 3.6 or later and has no third-party dependencies.

## Usage

- `fibonacci_recursive.py`: Recursive `fibonacci_of()` that recomputes the same subproblems over and over
- `fibonacci_memoized.py`: Recursive `fibonacci_of()` that caches computed numbers in a dictionary
- `fibonacci_class.py`: A callable `Fibonacci` class that memoizes the sequence in a list
- `fibonacci_func.py`: Iterative `fibonacci_of()` that uses a `for` loop

Each script prints the first fifteen Fibonacci numbers. For example:

```console
$ python fibonacci_func.py
5
8
13
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]
```

You can also import the class or function in a REPL session:

```pycon
>>> from fibonacci_class import Fibonacci
>>> fibonacci_of = Fibonacci()
>>> fibonacci_of(7)
13
```
