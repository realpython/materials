# The k-Nearest Neighbors (kNN) Algorithm in Python

This folder contains the sample code for the Real Python tutorial [The k-Nearest Neighbors (kNN) Algorithm in Python](https://realpython.com/knn-python/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script follows a section of the tutorial and downloads the [Abalone Dataset](https://archive.ics.uci.edu/dataset/1/abalone) from the UCI Machine Learning Repository when it runs:

- `abalone.py` loads the dataset and is shared by the other scripts.
- `explore_data.py` shows the first rows, a histogram of the rings, and the correlations.
- `knn_from_scratch.py` implements a kNN prediction with NumPy.
- `knn_scikit_learn.py` fits a kNN model with scikit-learn and plots its predictions.
- `knn_tuning.py` tunes the model with `GridSearchCV` and adds bagging.

```sh
(venv) $ python knn_from_scratch.py
(venv) $ python knn_scikit_learn.py
(venv) $ python knn_tuning.py
```
