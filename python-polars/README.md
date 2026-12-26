# Python Polars: A Lightning-Fast DataFrame Library

Supporting code for the Real Python tutorial [Python Polars: A Lightning-Fast DataFrame Library](https://realpython.com/polars-python/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
(venv) $ python -m pip install -r requirements.txt
```

To display the query plan in `lazy_api.py`, you also need [Graphviz](https://graphviz.org/download/) installed and added to your `PATH`.

If you want to install Polars with all of the library's optional dependencies, then you can also run:

```console
(venv) $ python -m pip install "polars[all]==2.2.0"
```

## Usage

Run any of the scripts to see the output from the matching section of the tutorial:

```console
(venv) $ python getting_started.py
(venv) $ python expressions_and_contexts.py
(venv) $ python lazy_api.py
(venv) $ python scanning_data.py
(venv) $ python polars_integration.py
```

Running `scanning_data.py` downloads the electric vehicle population data and saves it as `electric_cars.csv`.
