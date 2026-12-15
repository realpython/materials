# Linear Regression in Python

This folder contains the code examples from the Real Python tutorial [Linear Regression in Python](https://realpython.com/linear-regression-in-python/).

Each script mirrors one section of the tutorial:

- `simple_linear_regression.py`: Simple linear regression with scikit-learn
- `multiple_linear_regression.py`: Multiple linear regression with scikit-learn
- `polynomial_regression.py`: Polynomial regression with a single input
- `multiple_polynomial_regression.py`: Polynomial regression with two inputs
- `statsmodels_regression.py`: Advanced linear regression with statsmodels

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned requirements:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run any of the scripts:

```sh
(venv) $ python simple_linear_regression.py
```

The statsmodels summary shows the current date and time, so those two lines will differ from the tutorial's output.
