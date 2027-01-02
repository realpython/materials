# Data Engineer Interview Questions With Python

The files in this folder provide the code examples discussed in the tutorial [Data Engineer Interview Questions With Python](https://realpython.com/data-engineer-interview-questions-python/).

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code requires Python 3.11 or later. It was tested with Python 3.15, MongoDB 9.0, Redis 7.0, and the versions pinned in `requirements.txt`.

## Usage

Each script covers one database from the tutorial:

```console
(venv) $ python sqlite_example.py   # Relational databases (Q1 to Q4)
(venv) $ python mongodb_example.py  # Non-relational databases (Q5)
(venv) $ python redis_example.py    # Cache databases (Q7)
```

The SQLite script uses an in-memory database, so it needs no setup. The MongoDB script expects a server on `localhost:27017` and writes to the `example_database` database, which it drops again at the end. The Redis script expects a server on `localhost:6379` and stores one key with a one-hour expiry.
