# Python AI: How to Build a Neural Network & Make Predictions

This folder contains the sample code for the Real Python tutorial [Python AI: How to Build a Neural Network & Make Predictions](https://realpython.com/python-ai-neural-network/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script follows a section of the tutorial:

- `dot_product.py` computes the dot product of two vectors, first by hand and then with NumPy.
- `first_prediction.py` makes a prediction with a sigmoid layer, computes the error and its derivative, and updates the weights.
- `neural_network.py` defines the `NeuralNetwork` class and makes a prediction with random weights.
- `train.py` trains the network on a small dataset and saves a plot of the cumulative error to `cumulative_error.png`.

```sh
(venv) $ python dot_product.py
(venv) $ python first_prediction.py
(venv) $ python neural_network.py
(venv) $ python train.py
```

The weights start at random values, so the predictions and the error plot change from run to run.
