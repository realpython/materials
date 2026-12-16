# pandas GroupBy: Your Guide to Grouping Data in Python

This folder contains the sample code and datasets for the Real Python tutorial [pandas GroupBy: Your Guide to Grouping Data in Python](https://realpython.com/pandas-groupby/).

- `groupby-data.zip` holds the three datasets: `legislators-historical.csv`, `airqual.csv`, and `news.csv`.
- `pandas_legislators.py` loads the U.S. Congress dataset.
- `pandas_airqual.py` loads the air quality dataset.
- `pandas_news.py` loads the news aggregator dataset.
- `pandas_news_performance.py` compares `.groupby().apply()` with a vectorized version.

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Unzip `groupby-data.zip` into a folder called `groupby-data/` next to the scripts:

```console
(venv) $ unzip groupby-data.zip -x "__MACOSX/*" -d groupby-data/
```

## Usage

Import a dataset's `DataFrame` in the Python REPL:

```pycon
>>> from pandas_legislators import df
>>> df.tail()
```

Run the performance comparison as a script:

```console
(venv) $ python pandas_news_performance.py
```
