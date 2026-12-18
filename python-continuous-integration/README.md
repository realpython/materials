# Continuous Integration With Python: An Introduction

This folder provides the code examples for the Real Python tutorial [Continuous Integration With Python: An Introduction](https://realpython.com/python-continuous-integration/).

It holds the finished _CalculatorLibrary_ project from the tutorial, after the multiplication step in the _Make Changes_ section:

- `calculator.py`: the calculator library with `add()`, `subtract()`, and `multiply()`
- `test_calculator.py`: the `pytest` unit tests for the library
- `requirements.txt`: the pinned linter and test dependencies
- `.circleci/config.yml`: the CircleCI pipeline that installs the dependencies, lints the code, and runs the tests

The division function is left for you to add, as the tutorial suggests.

## Setup

Create and activate a virtual environment, then install the pinned requirements:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code requires Python 3.10 or later.

## Usage

Run the linter and the tests from this folder, the same way the CircleCI pipeline does:

```sh
(venv) $ flake8 --exclude=venv* --statistics
(venv) $ pytest -v --cov=calculator
```

To run the pipeline itself, copy the folder's contents into the root of your own GitHub repository, including the hidden `.circleci/` folder, and connect the repository to CircleCI.
