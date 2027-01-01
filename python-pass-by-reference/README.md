# Pass by Reference in Python: Background and Best Practices

This folder provides the code examples for the tutorial [Pass by Reference in Python: Background and Best Practices](https://realpython.com/python-pass-by-reference/).

## Setup

The examples only use Python's standard library, so there's nothing to install. You need Python 3.8 or later. The code was tested with Python 3.15.

## Usage

Run each script with Python to see the output that the tutorial discusses. For example:

```sh
$ python refcount.py
--- Before  assignment ---
References to value_1: 2
References to value_2: 2
--- After   assignment ---
References to value_1: 3
References to value_2: 2
--- After reassignment ---
References to value_1: 2
References to value_2: 3
```

| Script | Tutorial section |
| --- | --- |
| `pass_by_assignment.py` | Defining Pass by Reference |
| `addresses.py` | Contrasting Pass by Reference and Pass by Value |
| `greet_counter.py` | Returning Multiple Values |
| `tryparse.py` | Creating Conditional Multiple-Return Functions |
| `refcount.py` | Understanding Assignment in Python |
| `function_arguments.py` | Exploring Function Arguments |
| `return_and_reassign.py` | Best Practice: Return and Reassign |
| `object_attributes.py` | Best Practice: Use Object Attributes |
| `dicts_and_lists.py` | Best Practice: Use Dictionaries and Lists |
