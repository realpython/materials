# Python Logging: A Stroll Through the Source Code

This folder provides the code examples for the Real Python tutorial [Python Logging: A Stroll Through the Source Code](https://realpython.com/python-logging-source-code/).

## Setup

The examples use only Python's standard library, so there's nothing to install. They were tested with Python 3.15.

## Usage

Each script in this folder recreates one of the tutorial's examples. Run them from this folder:

```sh
$ python effective_level.py
$ python io_handler.py
$ python short_msg_filter.py
$ python no_handlers.py
$ python lazy_formatting.py
$ python logger_dict.py
$ python logging_error.py
$ python lottery.py
```

`logger_flow.py` writes an `INFO` record to `/tmp/records.log`.

The multi-handler example lives in `project/`. Run it from inside that folder, then inspect the log files that it writes to `/tmp/`:

```sh
$ cd project/
$ python main.py
$ cat /tmp/level-debug.log
$ cat /tmp/module-project-base.log
```

The `calculus/` package shows how a library attaches a `NullHandler` to its top-level logger. `calculus_user.py` imports it like an application would:

```sh
$ python calculus_user.py
```
