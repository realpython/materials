# How to Use Redis With Python

The files in this folder provide the code examples discussed in the tutorial [How to Use Redis With Python](https://realpython.com/python-redis/).

## Setup

You need a Redis server running on `localhost:6379`. Follow the tutorial to install Redis from source, then start it with the sample configuration file from this folder:

```console
$ sudo mkdir -p /etc/redis/
$ sudo cp 6379.conf /etc/redis/6379.conf
$ redis-server /etc/redis/6379.conf
```

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code requires Python 3.11 or later. It was tested with Python 3.15, Redis 8.12, and the versions pinned in `requirements.txt`.

## Usage

Each script covers one section of the tutorial:

```console
(venv) $ python pyhats.py          # Hashes, pipelines, and WATCH (database 1)
(venv) $ python key_expiry.py      # Key expiry and time-to-live (database 1)
(venv) $ python serialization.py   # JSON, YAML, and flattened keys (database 5)
(venv) $ python encryption.py      # Fernet encryption (database 5)
(venv) $ python compression.py     # bzip2 compression (database 5)
(venv) $ python hiredis_parser.py  # Which parser redis-py uses
```

To try the bot detector, first push a few IP addresses onto the `ips` list:

```console
(venv) $ python send_ips.py
```

Then start the watcher in a second shell. It prints the four addresses right away and keeps waiting for more:

```console
(venv) $ python ipwatcher.py
```

Back in the first shell, mimic a hat bot:

```console
(venv) $ python send_bot_traffic.py
```

Press Ctrl+C in the second shell to stop the watcher and print the blocklist.

**Note:** `serialization.py` calls `.flushdb()`, which clears every key in database 5.
