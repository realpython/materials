# NumPy's max() and maximum(): Find Extreme Values in Arrays

This folder contains the sample code that accompanies the Real Python
tutorial [NumPy's max() and maximum(): Find Extreme Values in Arrays](https://realpython.com/numpy-max-maximum/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then
install the requirements:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script mirrors one part of the tutorial:

| Script | Tutorial section |
| --- | --- |
| `array_basics.py` | Creating and using NumPy arrays |
| `find_max.py` | Using `max()` and exploring related maximum functions |
| `missing_values.py` | Handling missing values in `np.max()` and `np.maximum()` |
| `compare_arrays.py` | Using `np.maximum()` |
| `advanced_parameters.py` | Reusing memory with `out` and filtering arrays with `where` |
| `broadcasting.py` | Comparing differently shaped arrays with broadcasting |

Run any script with Python:

```console
(venv) $ python find_max.py
```

The scripts import their example data from `scores.py` and `temperatures.py`,
so keep all the files in the same folder.
