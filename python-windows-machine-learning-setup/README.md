# Setting Up Python for Machine Learning on Windows

This folder provides the sample code for the Real Python tutorial [Setting Up Python for Machine Learning on Windows](https://realpython.com/python-windows-machine-learning-setup/).

## Setup

The tutorial uses Conda. Create and activate an environment with the tested versions:

```sh
conda create --name nnxor python=3.13 keras=3.15 tensorflow=2.21
conda activate nnxor
```

Alternatively, you can install the pinned dependencies with `pip` into a virtual environment running Python 3.12 or 3.13, which are the versions that these pins support:

```sh
python -m pip install -r requirements.txt
```

## Usage

Train the XOR neural network and print its predictions:

```sh
python nnxor.py
```

Training runs for 5000 epochs and takes a couple of minutes. The final predictions should be close to `0`, `1`, `1`, and `0`.
