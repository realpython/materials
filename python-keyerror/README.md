# Python KeyError Exceptions and How to Handle Them

This folder provides the code examples for the Real Python tutorial [Python KeyError Exceptions and How to Handle Them](https://realpython.com/python-keyerror/).

## Setup

The scripts only use Python's standard library, so there's nothing to install. The code requires Python 3.6 or later.

## Usage

Each script asks you for a name and looks up that person's age in the `ages` dictionary:

- `ages.py` accesses the key directly, so a name that isn't in the dictionary raises a `KeyError`.
- `ages_get.py` uses `.get()`, so a missing name prints a fallback message instead.
- `ages_try.py` catches the `KeyError` with a `try` and `except` block.

Run a script and enter a name like `Michael` to see a missing key, or `Pam` to see a key that exists:

```sh
$ python ages.py
Get age for: Michael
Traceback (most recent call last):
  ...
KeyError: 'Michael'

$ python ages_get.py
Get age for: Michael
Michael's age is unknown.

$ python ages_try.py
Get age for: Pam
Pam is 28 years old.
```
