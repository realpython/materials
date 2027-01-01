# Build a Recommendation Engine With Collaborative Filtering

This folder provides the code examples for the Real Python tutorial [Build a Recommendation Engine With Collaborative Filtering](https://realpython.com/build-recommendation-engine-collaborative-filtering/).

## Setup

You need Python 3.12 or later. Surprise ships prebuilt wheels for Python 3.10 through 3.14. On newer Python versions, pip builds it from source, which requires a C compiler.

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

- `distances.py` compares the Euclidean and cosine distances between the example rating vectors.
- `load_data.py` loads a small ratings dataset from a pandas DataFrame and the built-in MovieLens 100k dataset.
- `recommender.py` configures an item-based `KNNWithMeans` algorithm with cosine similarity.
- `predict.py` trains the algorithm on the small dataset and predicts how user `E` would rate movie `2`.
- `knn_grid_search.py` and `svd_grid_search.py` tune `KNNWithMeans` and `SVD` with `GridSearchCV` on MovieLens 100k.

```console
(venv) $ python distances.py
(venv) $ python predict.py
(venv) $ python knn_grid_search.py
(venv) $ python svd_grid_search.py
```

The first time you load MovieLens 100k, Surprise asks whether it may download the dataset. Answer `Y`, and it saves the files to `~/.surprise_data/`.

The grid searches shuffle the cross-validation folds, so the RMSE you see varies slightly from run to run. The best parameters should match the tutorial.
