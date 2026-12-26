# Generative Adversarial Networks: Build Your First Models

This folder contains the sample code for the Real Python tutorial [Generative Adversarial Networks: Build Your First Models](https://realpython.com/generative-adversarial-networks/).

## Setup

You need Python 3.11 or later. Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script follows one of the tutorial's two examples:

- `sine_gan.py` trains a GAN on points sampled from a sine curve and saves the training data and the generated samples to `sine_training_data.png` and `sine_generated_samples.png`.
- `mnist_gan.py` downloads the MNIST dataset into the current directory, trains a GAN on the handwritten digits, and saves the training data and the generated digits to `mnist_training_data.png` and `mnist_generated_samples.png`.

```sh
(venv) $ python sine_gan.py
(venv) $ python mnist_gan.py
```

The first script trains in about a minute on a CPU. The second one trains for fifty epochs, which takes about an hour on a CPU and a few minutes on a GPU. Both scripts seed PyTorch's random number generator, so repeated runs on the same machine produce the same results.

## About the Author

Renato Candido - <https://realpython.com/team/rcandido/>

## License

Distributed under the MIT license. See [`LICENSE`](../LICENSE) for more information.
