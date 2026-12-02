# Thinking Recursively in Python

This folder provides the code examples for the Real Python tutorial [Thinking Recursively in Python](https://realpython.com/python-thinking-recursively/).

## Setup

The code uses only the standard library, so there's nothing to install. It was tested with Python 3.15.

## Usage

Run any script with Python to see the output shown in the tutorial:

```console
$ python deliver_presents_recursive.py
Delivering presents to Eric's house
Delivering presents to Kenny's house
Delivering presents to Kyle's house
Delivering presents to Stan's house
```

### Dear Pythonic Santa Claus

- `houses.py`: The list of houses that Santa delivers presents to
- `deliver_presents_iterative.py`: Delivers the presents with a `for` loop
- `deliver_presents_recursive.py`: Divides the deliveries among manager and worker elves recursively

### Recursive Functions

- `factorial_recursive.py`: Recursive `factorial_recursive()` with a base case of `n == 1`

### Maintaining State

- `sum_recursive_threaded.py`: Sums `1` through `10` by threading the state through each recursive call
- `sum_recursive_global.py`: Sums `1` through `10` by keeping the state in global variables

### Recursive Data Structures

- `attach_head.py`: Builds a list by recursively attaching elements to its head
- `list_sum_recursive.py`: Sums a list by decomposing it into its head and a smaller list

### Naive Recursion Is Naive

- `fibonacci_naive.py`: Recursive Fibonacci that prints every call it makes
- `fibonacci_cached.py`: The same function decorated with `functools.lru_cache`, so each value is calculated once

```console
$ python fibonacci_cached.py
Calculating F(5), Calculating F(4), Calculating F(3), Calculating F(2), Calculating F(1), Calculating F(0), 5
```
