# How to Implement a Python Stack

This folder provides the code examples for the Real Python tutorial [How to Implement a Python Stack](https://realpython.com/how-to-implement-python-stack/).

## Setup

The scripts only use the Python standard library, so there's nothing to install. They were tested with Python 3.15 and run on any supported Python 3 version.

## Usage

Each script builds a stack with one of the implementations from the tutorial, pushes three items, pops them off in Last-In/First-Out order, and then shows what happens when you pop from an empty stack:

```sh
$ python list_stack.py
$ python deque_stack.py
$ python lifo_queue_stack.py
```

- `list_stack.py` uses a built-in `list` with `.append()` and `.pop()`.
- `deque_stack.py` uses `collections.deque` with the same interface.
- `lifo_queue_stack.py` uses the thread-safe `queue.LifoQueue` with `.put()` and `.get()`.
