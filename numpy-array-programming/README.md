# Look Ma, No for Loops: Array Programming With NumPy

This folder contains the sample code and image that accompany the Real Python
tutorial [Look Ma, No for Loops: Array Programming With NumPy](https://realpython.com/numpy-array-programming/).

## Setup

Create and activate a virtual environment, then install the requirements:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script is self-contained and mirrors one section of the tutorial. The
scripts that use random data seed the generator, but because each script
starts from a fresh seed, the random values can differ from the ones shown in
the tutorial.

| Script | Tutorial section |
| --- | --- |
| `array_shape.py` | Getting into Shape: Intro to NumPy Arrays |
| `count_transitions.py` | Counting: Easy as 1, 2, 3... |
| `max_profit.py` | Buy Low, Sell High |
| `axes.py` | Intermezzo: Understanding Axes Notation |
| `broadcasting.py` | Broadcasting |
| `can_broadcast.py` | Broadcasting: checking whether arrays can be broadcast |
| `clustering.py` | Clustering Algorithms |
| `amortization.py` | Amortization Tables |
| `image_patches.py` | Image Feature Extraction |

Run any script with Python:

```console
(venv) $ python amortization.py
```

The scripts that draw plots open them in a Matplotlib window.
`image_patches.py` reads `lexington.png` from this folder, so run it from
this directory.

## Image Credit

- lexington.png: USS Lexington (CV-2), October 1941, photo [80-G-416362](https://www.history.navy.mil/our-collections/photography/numerical-list-of-images/nara-series/80-g/80-G-410000/80-G-416362.html), U.S. Navy, Naval History and Heritage Command
