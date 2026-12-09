# Caching in Python Using the LRU Cache Strategy

This folder contains the sample code for the Real Python tutorial [Caching in Python Using the LRU Cache Strategy](https://realpython.com/lru-cache-python/).

## Setup

You need Python 3.10 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Cache articles in a dictionary:

```console
(venv) $ python caching.py
```

Count the ways to climb a staircase, first with plain recursion and then with `@lru_cache`:

```console
(venv) $ python stairs.py
(venv) $ python stairs_lru_cache.py
(venv) $ python stairs_cache_info.py
```

The uncached `stairs.py` takes a while to finish because it times thirty calls to `steps_to(30)`.

Monitor the Real Python feed without and with the time-based `@timed_lru_cache` decorator from `timed_lru_cache.py`. Both scripts run until you press <kbd>Ctrl</kbd>+<kbd>C</kbd>:

```console
(venv) $ python monitor.py
(venv) $ python monitor_cached.py
```
