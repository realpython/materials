# The Python math Module: Everything You Need to Know

This folder contains the sample code for the Real Python tutorial [The Python math Module: Everything You Need to Know](https://realpython.com/python-math-module/).

## Setup

The scripts only use Python's standard library, so there's nothing to install. The tutorial was tested with Python 3.15. Every script except `newer_additions.py` runs on Python 3.9 or later. `newer_additions.py` requires Python 3.15 or later because it imports the `math.integer` module and calls `math.fmax()`.

## Usage

Each script mirrors one section of the tutorial. Run them with the Python interpreter:

```console
$ python constants.py
$ python factorials.py
$ python rounding.py
$ python closeness.py
$ python powers.py
$ python exponentials.py
$ python logarithms.py
$ python other_functions.py
$ python newer_additions.py
$ python complex_numbers.py
```

| Script | Tutorial section |
| --- | --- |
| `constants.py` | Constants of the `math` Module |
| `factorials.py` | Find Factorials With Python `factorial()` |
| `rounding.py` | `ceil()`, `floor()`, and `trunc()` |
| `closeness.py` | Find the Closeness of Numbers With Python `isclose()` |
| `powers.py` | Calculate the Power of a Number With `pow()` |
| `exponentials.py` | Find the Natural Exponent With `exp()` and the radioactive decay example |
| `logarithms.py` | Logarithmic Functions and the half-life example |
| `other_functions.py` | Other Important `math` Module Functions |
| `newer_additions.py` | Newer Additions to the `math` Module |
| `complex_numbers.py` | `cmath` vs `math` |

The timing numbers printed by `factorials.py`, `powers.py`, and `exponentials.py` depend on your machine, but the relative order should match the tutorial.
