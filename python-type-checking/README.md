# Python Type Checking (Guide)

Code examples from the [Python Type Checking (Guide)](https://realpython.com/python-type-checking/) tutorial on [Real Python](https://realpython.com/).

## Setup

You need Python 3.11 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

The files follow the tutorial's sections:

- `game_001.py`, `game_002.py`, and `game_003.py` are the stages of the card game, from plain functions with no type hints to the object-oriented version.
- `dogs_001.py` and `dogs_002.py` show how to annotate methods that return an instance of their own class, first with string annotations and then with `typing.Self`.
- `hearts.py` is the full, type-hinted Hearts game.
- `jokes.py` and `pyjokes.pyi` are the untyped-library and stub-file examples.
- `table.py` is the Typeshed example.

Run any of the programs with Python, and check them with mypy:

```console
(venv) $ python hearts.py GeirArne Aldren Joanna Brad
(venv) $ mypy hearts.py
```

To let mypy use the `pyjokes.pyi` stub file, point `MYPYPATH` to this folder:

```console
(venv) $ MYPYPATH=. mypy jokes.py
```
