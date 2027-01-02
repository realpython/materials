# PyTorch vs TensorFlow for Your Python Deep Learning Project

This folder contains the sample code for the Real Python tutorial [PyTorch vs TensorFlow for Your Python Deep Learning Project](https://realpython.com/pytorch-vs-tensorflow/).

## Setup

The code was tested with Python 3.14. TensorFlow doesn't publish wheels for Python 3.15 yet, so use Python 3.14 or older.

Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Keep the NumPy pin. TensorFlow 2.22.1 fails to import with NumPy 2.6.0 ([tensorflow/tensorflow#131900](https://github.com/tensorflow/tensorflow/issues/131900)), which is what an unpinned install picks up.

The `torch` pin installs the default PyTorch build for your platform. On Linux, that build bundles CUDA libraries and is several gigabytes. If you only have a CPU, you can install the smaller CPU-only build instead:

```sh
(venv) $ python -m pip install torch==2.16.0 --index-url https://download.pytorch.org/whl/cpu
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script matches one code block in the tutorial. Run them in the order of the tutorial's sections:

```sh
(venv) $ python tf2_multiply.py
(venv) $ python tf1_session.py
(venv) $ python keras_regression.py
(venv) $ python tf_module_regression.py
(venv) $ python torch_multiply.py
```

The tutorial assumes that your features are stored in `X_train` and the matching targets in `y_train`. The `data.py` module generates a small synthetic regression data set with ten features that both training scripts import, so the loss values you see will differ from run to run only as much as the random weight initialization changes them.

TensorFlow prints a few informational messages about CPU instructions and CUDA when it starts. You can hide them by setting `TF_CPP_MIN_LOG_LEVEL=2` before running the scripts.
