# Defining Main Functions in Python

This folder contains the sample code for the Real Python tutorial [Defining Main Functions in Python](https://realpython.com/python-main-function/).

## Setup

The scripts use only the Python standard library, so you don't need to install any packages. Any current Python 3 version works. The code was tested on Python 3.15.

## Usage

Run `execution_methods.py` in different ways to see how the value of `__name__` changes:

```console
$ python execution_methods.py
$ python -m execution_methods
$ python -c "import execution_methods"
```

Run `best_practices.py` as a script to execute the whole data pipeline in `main()`:

```console
$ python best_practices.py
```

Or import it in a REPL session to reuse its functions without running `main()`:

```pycon
>>> import best_practices as bp
This is my file to demonstrate best practices.
>>> bp.process_data("Data from a file")
```
