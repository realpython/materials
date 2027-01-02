# Using the "and" Boolean Operator in Python

This folder provides the code examples for the Real Python tutorial [Using the "and" Boolean Operator in Python](https://realpython.com/python-and-operator/).

## Setup

The scripts only use the standard library, so there's nothing to install. The tutorial's code was tested with Python 3.15, and the scripts run on Python 3.6 or later.

## Usage

You can run each script directly by specifying its name:

```sh
$ python <filename>.py
```

Each script collects one part of the tutorial, in the order the tutorial presents it:

| Script | Tutorial section |
| --- | --- |
| [`boolean_type.py`](./boolean_type.py) | Working With Boolean Logic in Python |
| [`boolean_expressions.py`](./boolean_expressions.py) | Getting Started With Python's `and` Operator, Using Python's `and` Operator With Boolean Expressions |
| [`short_circuit.py`](./short_circuit.py) | Short-Circuiting the Evaluation |
| [`common_objects.py`](./common_objects.py) | Using Python's `and` Operator With Common Objects, Mixing Boolean Expressions and Objects, Combining Python Logical Operators |
| [`age.py`](./age.py) | `if` Statements |
| [`pressure.py`](./pressure.py) | `while` Loops |
| [`pressure_single_loop.py`](./pressure_single_loop.py) | `while` Loops (the single-loop refactoring from the note) |
| [`non_boolean_contexts.py`](./non_boolean_contexts.py) | Using Python's `and` Operator in Non-Boolean Contexts |
| [`flat_if.py`](./flat_if.py) | Flattening Nested `if` Statements |
| [`numeric_ranges.py`](./numeric_ranges.py) | Checking Numeric Ranges |
| [`chained_calls.py`](./chained_calls.py) | Chaining Function Calls Conditionally |

## A Note on the Examples

Most of the tutorial's examples are REPL sessions. In the scripts, values that the REPL would echo are passed to `print()`, or to `repr()` when the type of the result matters.

`age.py` asks for your input once. `pressure.py` and `pressure_single_loop.py` use random pressure readings, so their output changes from run to run. `chained_calls.py` creates a `hello.txt` file in the current working directory.
