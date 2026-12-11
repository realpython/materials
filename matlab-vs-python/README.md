# MATLAB vs Python: Why and How to Make the Switch

This folder contains the sample code for the Real Python tutorial [MATLAB vs Python: Why and How to Make the Switch](https://realpython.com/matlab-vs-python/).

## Setup

The tutorial recommends the Anaconda distribution, which already includes NumPy, SciPy, and Matplotlib. If you use Python from python.org instead, then create and activate a virtual environment and install the pinned requirements:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code was tested on Python 3.15 with NumPy 2.5.5, SciPy 1.18.1, and Matplotlib 3.11.2. Python 3.12 or later is required.

## Usage

Each script mirrors one part of the tutorial. The tutorial shows most of this code typed into the Spyder console, so the scripts print the values that the console would display, and they catch the exceptions that the tutorial raises on purpose so that you can see the error messages.

| Script | Tutorial section |
| --- | --- |
| `temp.py` | Running Code in Files in Spyder |
| `syntax_basics.py` | You Will Probably See This Syntax |
| `functions.py` | Function definitions, arguments, and `if`/`elif`/`else` instead of `switch` |
| `namespaces.py` | Namespaces and anonymous functions with `lambda` |
| `string_arrays.py` | There Is One String Type in Python |
| `array_operations.py` | An Overview of Basic Array Operations |
| `pythonic_tips.py` | Tips and Tricks to Make Your Code Pythonic |

Run any script with Python:

```console
(venv) $ python array_operations.py
```

`temp.py` is the starting file that Spyder opens in its editor. Open it in Spyder to try the `# %%` code cells, or run it directly like the other scripts.
