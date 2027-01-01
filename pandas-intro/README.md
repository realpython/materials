# Explore Your Dataset With Python and Pandas

Code snippets supplementing the [Using pandas and Python to Explore Your Dataset](https://realpython.com/pandas-python-explore-dataset/) article on [Real Python](https://realpython.com/).

## Setup

You'll need Python 3.11 or later. Consider creating a [Python virtual environment](https://realpython.com/python-virtual-environments-a-primer/) before installing the dependencies:

```console
$ python3 -m venv .venv/ --prompt pandas-intro
$ source .venv/bin/activate
(pandas-intro) $ python -m pip install -r requirements.txt
```

## Usage

Open `pandas_intro.ipynb` in Jupyter and run the cells from top to bottom. The first code cell downloads the NBA dataset (`nba_all_elo.csv`) into the current folder:

```console
(pandas-intro) $ python -m pip install jupyterlab
(pandas-intro) $ jupyter lab pandas_intro.ipynb
```
