# LBYL vs EAFP: Preventing or Handling Errors in Python

This folder provides the code examples for the Real Python tutorial [LBYL vs EAFP: Preventing or Handling Errors in Python](https://realpython.com/python-lbyl-vs-eafp/).

## Setup

The scripts only use Python's standard library, so there's nothing to install. The code requires Python 3.6 or later.

## Usage

Run any script with Python:

```sh
$ python to_integer.py
```

When the tutorial shows both versions of a function, the function names end in `_lbyl` and `_eafp` so that you can compare them side by side:

- `missing_keys.py` handles a missing dictionary key in both styles.
- `to_integer.py` converts strings to integers and shows the repeated check in the LBYL version.
- `divide.py` compares the readability of both styles.
- `char_frequency.py` counts characters and times both versions. The timing takes a while to run.
- `negative_numbers.py` shows how an incomplete LBYL check misses negative numbers.
- `greeting.py` shows how side effects in a `try` block can leave a file in an undesired state. It writes a `hello.txt` file to your current directory.
- `word_frequency.py` counts words and times both versions.
- `duck_typing.py` replaces type and attribute checks with EAFP.
- `read_file.py` opens a file that may not exist.

The `sample_data.py` module holds the text that both frequency scripts use. Your timing results will differ from the ones in the tutorial because they depend on your machine and Python version.
