# Using the "not" Boolean Operator in Python

This folder provides the code examples for the Real Python tutorial [Using the "not" Boolean Operator in Python](https://realpython.com/python-not-operator/).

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
| [`boolean_logic.py`](./boolean_logic.py) | Working With Boolean Logic in Python |
| [`not_basics.py`](./not_basics.py) | Getting Started With Python's `not` Operator |
| [`if_statements.py`](./if_statements.py) | `if` Statements |
| [`guess.py`](./guess.py) | `while` Loops |
| [`toggle.py`](./toggle.py) | Using the `not` Operator in Non-Boolean Contexts |
| [`not_function.py`](./not_function.py) | Using the Function-Based `not` Operator |
| [`best_practices.py`](./best_practices.py) | Working With Python's `not` Operator: Best Practices |

## A Note on the Examples

Most of the tutorial's examples are REPL sessions. In the scripts, values that the REPL would echo are passed to `print()`. The `False == not True` example, which raises a `SyntaxError` on purpose, is evaluated with `eval()` so that the script can catch the error and print its message.

`guess.py` is the interactive number-guessing game from the tutorial, so it asks for your name and your guesses.
