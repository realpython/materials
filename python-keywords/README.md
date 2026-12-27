# Python Keywords: An Introduction

This folder provides the code examples for the Real Python tutorial [Python Keywords: An Introduction](https://realpython.com/python-keywords/).

## Setup

The scripts use only the standard library, so there's nothing to install. They run on Python 3.12 or later, with one exception: `lazy_keyword.py` needs Python 3.15 or later because it uses the `lazy` soft keyword, which older versions reject with a `SyntaxError`.

## Usage

Each script collects the examples from one section of the tutorial. Run them from inside this folder, because `structure_keywords.py` reads `names.txt` from the current directory:

```console
$ python iteration_keywords.py
```

| Script | Tutorial Section |
| --- | --- |
| `value_keywords.py` | Value Keywords: `True`, `False`, `None` |
| `operator_keywords.py` | Operator Keywords: `and`, `or`, `not`, `in`, `is` |
| `iteration_keywords.py` | Iteration Keywords: `for`, `while`, `break`, `continue`, `else` |
| `structure_keywords.py`, `names.txt` | Structure Keywords: `def`, `class`, `with`, `as`, `pass`, `lambda` |
| `returning_keywords.py` | Returning Keywords: `return`, `yield` |
| `import_keywords.py` | Import Keywords: `import`, `from`, `as` |
| `exception_keywords.py` | Exception-Handling Keywords: `try`, `except`, `raise`, `finally`, `else`, `assert` |
| `variable_keywords.py` | Variable Handling Keywords: `del`, `global`, `nonlocal` |
| `soft_keywords.py` | Soft Keywords and Their Usage: `match`, `case`, `_`, `type` |
| `lazy_keyword.py` | The `lazy` Soft Keyword (Python 3.15 or later) |
| `identify_keywords.py` | How to Identify Python Keywords |
| `deprecated_keywords.py` | Deprecated Python Keywords |
