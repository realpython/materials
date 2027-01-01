# The Python pickle Module: How to Persist Objects in Python

This folder contains the sample code for the Real Python tutorial [The Python pickle Module: How to Persist Objects in Python](https://realpython.com/python-pickle-module/).

## Setup

Create and activate a virtual environment, then install the requirements. You'll need Python 3.9 or later. Use Python 3.14 or earlier for `pickling_dill.py`, because `dill` 0.4.1 can't serialize functions on Python 3.15:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

On Windows, activate the virtual environment with `venv\Scripts\activate` instead.

## Usage

Each script matches a section of the tutorial. Run a script with your Python interpreter:

```console
$ python pickling.py
```

The scripts are:

- `pickling.py`: Pickle and unpickle a custom object.
- `pickling_error.py`: Show that `pickle` can't serialize a `lambda` (this script raises a `PicklingError` on purpose).
- `pickling_dill.py`: Serialize a `lambda` with the `dill` library.
- `custom_pickling.py`: Exclude an attribute from pickling with `.__getstate__()`.
- `custom_unpickling.py`: Restore an excluded attribute with `.__setstate__()`.
- `compress_pickle.py`: Compress a pickled object with `bz2`.
- `danger.py`: Build a malicious pickle that runs a command (harmless `echo`) when loaded. Run this first to create `payload.pkl`.
- `open_payload.py`: Unpickle `payload.pkl` to see the embedded command run.
- `safe_loads.py`: Restrict what the unpickler may rebuild with a custom `Unpickler`.
- `signing.py`: Sign and verify pickles with `hmac`.
