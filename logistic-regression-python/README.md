# Logistic Regression in Python

This folder contains the code examples from the Real Python tutorial [Logistic Regression in Python](https://realpython.com/logistic-regression-python/).

Each script mirrors one section of the tutorial:

- `sklearn_example_1.py`: Single-variate binary classification with scikit-learn, including the improved model and the confusion matrix heatmap
- `sklearn_example_2.py`: A second, not linearly separable binary classification problem with scikit-learn
- `statsmodels_example.py`: The same problem solved with StatsModels and its `Logit` class
- `handwriting_recognition.py`: Multiclass classification of handwritten digits with scikit-learn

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
(venv) $ python sklearn_example_1.py
```

The scripts that draw a heatmap open a Matplotlib window. The StatsModels summary shows the current date and time, so those two lines will differ from the tutorial's output.
