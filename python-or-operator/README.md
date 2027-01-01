# Using the "or" Boolean Operator in Python

This folder provides the code examples for the Real Python tutorial [Using the "or" Boolean Operator in Python](https://realpython.com/python-or-operator/).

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
| [`boolean_expressions.py`](./boolean_expressions.py) | Using `or` With Boolean Expressions, Using `or` With Common Objects, Mixing Boolean Expressions and Objects |
| [`short_circuit.py`](./short_circuit.py) | Short-Circuit Evaluation |
| [`if_statements.py`](./if_statements.py) | `if` Statements |
| [`while_loops.py`](./while_loops.py) | `while` Loops |
| [`default_values.py`](./default_values.py) | Non-Boolean Contexts, Default Values for Variables, Default `return` Values |
| [`mutable_defaults.py`](./mutable_defaults.py) | Mutable Default Arguments |
| [`zero_division.py`](./zero_division.py) | Zero Division |
| [`lambda_expressions.py`](./lambda_expressions.py) | Multiple Expressions in `lambda` |

## A Note on the Examples

Most of the tutorial's examples are REPL sessions. In the scripts, values that the REPL would echo are passed to `print()`. Examples that raise an exception on purpose catch it and print the error message instead.

`if_statements.py` asks for your input once, and `while_loops.py` uses a simulated `measure_temp()` function that returns three fixed readings, so the loop takes about a minute to finish because of the 30-second pauses from the tutorial.
