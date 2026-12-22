# Stochastic Gradient Descent Algorithm With Python and NumPy

This folder contains the sample code that accompanies the Real Python
tutorial [Stochastic Gradient Descent Algorithm With Python and NumPy](https://realpython.com/gradient-descent-algorithm-python/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then
install the requirements:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

TensorFlow is only needed for `tensorflow_sgd.py`. Its wheels currently
support Python 3.10 to 3.14.

## Usage

Each script mirrors one section of the tutorial and prints the results that
the tutorial shows:

| Script | Tutorial section |
| --- | --- |
| `basic_gradient_descent.py` | Implementation of basic gradient descent, learning rate impact, and short examples |
| `regression_data.py` | Shared data and the `ssr_gradient()` function for linear regression |
| `regression_gradient_descent.py` | Ordinary least squares with gradient descent |
| `gradient_descent.py` | Improvement of the code with input checks and data types |
| `sgd_minibatch.py` | Stochastic gradient descent with minibatches |
| `sgd_momentum.py` | Momentum in stochastic gradient descent |
| `sgd_random_start.py` | Random start values |
| `tensorflow_sgd.py` | Gradient descent in Keras and TensorFlow |

Run any script from this folder:

```console
(venv) $ python sgd_minibatch.py
array([5.63093736, 0.53982921])
```
