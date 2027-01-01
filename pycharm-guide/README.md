# PyCharm for Productive Python Development (Guide)

This folder provides the code examples for the Real Python tutorial [PyCharm for Productive Python Development (Guide)](https://realpython.com/pycharm-guide/).

## Setup

The tutorial walks you through creating a PyCharm project with its own virtual environment. If you want to run the files outside PyCharm, create a virtual environment with Python 3.15 and install the only dependency, which the external-tools section of the tutorial uses:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

| File | Section of the tutorial | Notes |
| --- | --- | --- |
| `guess_game.py` | Writing and debugging code | Contains the `randint` bug on purpose, which you track down in the debugging section. |
| `guess_game_fixed.py` | Debugging code | The game after you fix line 10. |
| `calculator.py` | Testing code | The class you generate tests for. |
| `test_calculator.py` | Testing code | The final state of the test file. `test_multiply()` is meant to fail. |
| `example.py` | Using plugins and external tools | Deliberately breaks Flake8 rules so that the external tool has something to report. |

Run the game with `python guess_game_fixed.py`, the tests with `python -m unittest`, and Flake8 with `python -m flake8 example.py`.
