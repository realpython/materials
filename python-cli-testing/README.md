# 4 Techniques for Testing Python Command-Line (CLI) Apps

This folder provides the code examples for the Real Python tutorial [4 Techniques for Testing Python Command-Line (CLI) Apps](https://realpython.com/python-cli-testing/).

## Setup

Create and activate a virtual environment, then install the pinned requirements:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code requires Python 3.10 or later.

## Usage

`testapp.py` is the tutorial's starting app. It contains the bugs that the tutorial hunts down on purpose, so running it fails with a `KeyError`:

```sh
(venv) $ python testapp.py
```

`test_testapp.py` holds the `pytest` fixture and the unit test for `initial_transform()`. The `dict` case fails until you fix the function in the Unit Test Exercise:

```sh
(venv) $ python -m pytest
```

The loop that runs the app sits under an `if __name__ == "__main__":` guard, so `pytest` can import `testapp` without running it.
