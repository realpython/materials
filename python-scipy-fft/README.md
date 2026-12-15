# Fourier Transforms With scipy.fft: Python Signal Processing

This folder contains the sample code for the Real Python tutorial [Fourier Transforms With scipy.fft: Python Signal Processing](https://realpython.com/python-scipy-fft/).

## Setup

You'll need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script covers one part of the tutorial's noise-removal example. Run them from this folder:

```console
(venv) $ python sine_wave.py
(venv) $ python mix_tones.py
(venv) $ python fft_spectrum.py
(venv) $ python rfft_spectrum.py
(venv) $ python remove_noise.py
```

- `sine_wave.py` plots a 2 hertz sine wave.
- `mix_tones.py` mixes a 400 Hz tone with 4000 Hz noise, plots the result, and saves it as `mysinewave.wav`.
- `fft_spectrum.py` plots the frequency spectrum computed with `fft()`.
- `rfft_spectrum.py` plots the faster real-input spectrum computed with `rfft()`.
- `remove_noise.py` filters out the 4000 Hz noise, plots the cleaned signal, and saves it as `clean.wav`.
