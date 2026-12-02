# Python pandas: Tricks & Features You May Not Know

This folder contains the sample code for the Real Python tutorial [Python pandas: Tricks & Features You May Not Know](https://realpython.com/python-pandas-tricks/).

- `pandas_startup.py` configures pandas display options at interpreter startup (trick #1).
- `membership_map.py` bins the values of a Series by group membership with `Series.map()` (trick #7).

## Setup

You need Python 3.11 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Point `PYTHONSTARTUP` at the startup script to launch an interpreter session with pandas imported and your display options set:

```console
(venv) $ PYTHONSTARTUP=pandas_startup.py python
>>> pd.get_option("display.max_rows")
14
```

Run the membership mapping example as a script:

```console
(venv) $ python membership_map.py
0    North America
1    North America
2    North America
3           Europe
4           Europe
5            other
dtype: str
```
