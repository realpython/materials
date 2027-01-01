# NumPy, SciPy, and pandas: Correlation With Python

This folder contains the sample code for the Real Python tutorial [NumPy, SciPy, and pandas: Correlation With Python](https://realpython.com/numpy-scipy-pandas-correlation-python/).

The tutorial works through its examples in the REPL. Here, each section is collected into a script that you can run end to end, so you can see every result at once and then change the numbers to see what happens.

## Setup

Create and activate a virtual environment, then install the requirements:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

`requirements.txt` pins the versions that the tutorial's examples were verified against, using Python 3.15. Python 3.12 or later is required. Newer releases of the libraries will usually work too, but NumPy 2 changed how scalars are displayed, so output from older NumPy versions won't match the tutorial exactly.

## Usage

After creating and activating your virtual environment and installing the dependencies, you can run each script on its own:

```console
(venv) $ python numpy_correlation.py
```

The calculation scripts print their results to the terminal. The two plotting scripts open a Matplotlib window instead.

| File | Tutorial section |
| --- | --- |
| `numpy_correlation.py` | Example: NumPy Correlation Calculation |
| `scipy_correlation.py` | Example: SciPy Correlation Calculation |
| `pandas_correlation.py` | Example: pandas Correlation Calculation |
| `linear_regression.py` | Linear Regression: SciPy Implementation |
| `pearson_numpy_scipy.py` | Pearson Correlation: NumPy and SciPy Implementation |
| `pearson_pandas.py` | Pearson Correlation: pandas Implementation |
| `rank_scipy.py` | Rank: SciPy Implementation |
| `rank_correlation_scipy.py` | Rank Correlation: NumPy and SciPy Implementation |
| `rank_correlation_pandas.py` | Rank Correlation: pandas Implementation |
| `plot_regression_line.py` | X-Y Plots With a Regression Line |
| `plot_heatmap.py` | Heatmaps of Correlation Matrices |

Every script defines the same small dataset at the top, so you can swap in your own numbers and rerun it to see how the three correlation coefficients respond.
