# Python's doctest: Document and Test Your Code at Once

This folder provides the code examples for the Real Python tutorial [Python's doctest: Document and Test Your Code at Once](https://realpython.com/python-doctest/).

## Setup

The examples only use the Python standard library. To run the `doctest` tests with pytest, install it first:

```console
$ python -m pip install pytest==9.2.0
```

## Usage

Run the tests in any of the files with `doctest`, adding `-v` for verbose output:

```console
$ python -m doctest -v printed_output.py
```

Run the examples in `calculations/` from inside that folder:

```console
$ cd calculations/
$ python -m doctest -v test_calculations.txt
$ python test_calculations.py
$ pytest --doctest-glob="test_calculations.txt"
```

The tests in `failing_tests.py` and `identity.py`, and the first test class in `user.py`, demonstrate failures, so they're expected to fail. The tests in `options_no_directives.txt` need the option flags that you learn about in the tutorial.
