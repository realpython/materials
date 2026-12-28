# Ruff: A Modern Python Linter for Error-Free and Maintainable Code

This folder provides the code examples for the Real Python tutorial [Ruff: A Modern Python Linter for Error-Free and Maintainable Code](https://realpython.com/ruff-python/).

## Setup

You need Python 3.7 or later. Create a virtual environment and install Ruff:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

| File | Section of the tutorial | Notes |
| --- | --- | --- |
| `one_ring.py` | Formatting Your Python Code | The script after you fix both linting errors and run `ruff format`. |
| `ruff.toml` | Configuring Ruff | The sample configuration. Ruff picks it up when you run it in this folder. |

Run the script, then lint it and check its formatting:

```console
(venv) $ python one_ring.py
(venv) $ ruff check
(venv) $ ruff format --check
```

## Follow Along From the Start

The tutorial starts with a version of `one_ring.py` that contains errors on purpose. To follow along, copy that code from the [Checking for Errors](https://realpython.com/ruff-python/#checking-for-errors) section into a new, empty folder outside this one. That way, `ruff.toml` doesn't change which rules Ruff checks.
