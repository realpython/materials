# Unicode & Character Encodings in Python: A Painless Guide

This folder contains sample code for the Real Python tutorial [Unicode & Character Encodings in Python: A Painless Guide](https://realpython.com/python-encodings-guide/).

## Setup

The scripts use only the Python standard library. You need Python 3.9 or later, because `make_uchr.py` uses `str.removeprefix()`. The tutorial's examples were verified on Python 3.15.

## Usage

Run each script from this folder:

```sh
$ python bits.py
$ python make_uchr.py
$ python encode_decode.py
```

- `bits.py`: `make_bitseq()`, `n_possible_values()`, and `n_bits_required()` from the sections on ASCII and bits
- `make_uchr.py`: `make_uchr()` from the section on escape sequences
- `encode_decode.py`: encoding and decoding with UTF-8, and how many bytes different characters take
