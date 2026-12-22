# Python's Counter: The Pythonic Way to Count Objects

This folder provides the code examples for the Real Python tutorial [Python's Counter: The Pythonic Way to Count Objects](https://realpython.com/python-counter/).

## Setup

The code requires Python 3.11 or later. The `symmetric_difference.py` script uses the `^` operator on counters, which needs Python 3.15 or later.

Only `matplotlib_chart.py` has a third-party dependency. To run it, create and activate a virtual environment, then install Matplotlib:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script mirrors one section of the tutorial and prints the results you see in the article:

```sh
(venv) $ python counting_objects.py
(venv) $ python counter_basics.py
(venv) $ python letters.py
(venv) $ python bar_chart.py
(venv) $ python matplotlib_chart.py
(venv) $ python mode.py
(venv) $ python count_files.py Pictures/
(venv) $ python multisets.py
(venv) $ python symmetric_difference.py
```

`count_files.py` takes a directory as an optional argument and defaults to the current directory. `letters.py` reads `pyzen.txt` from this folder.
