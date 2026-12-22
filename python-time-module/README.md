# A Beginner's Guide to the Python `time` Module

This folder contains the sample code for the Real Python tutorial [A Beginner's Guide to the Python `time` Module](https://realpython.com/python-time-module/).

## Setup

You only need Python 3.3 or later. The scripts use the standard library only, so there's nothing to install. The code was tested with Python 3.15.

## Usage

Each script matches a section of the tutorial. Run any of them from this folder:

```sh
$ python seconds.py
$ python data_structures.py
$ python seconds_to_object.py
$ python object_to_seconds.py
$ python object_to_string.py
$ python string_to_object.py
$ python suspending_execution.py
$ python measuring_performance.py
```

Most output depends on when and where you run the code, so your timestamps will differ from the tutorial's. The examples in `seconds_to_object.py` and `object_to_seconds.py` that use fixed timestamps match the tutorial's output exactly when your local time zone is US Central Time. To try that, set the `TZ` environment variable on Linux or macOS:

```sh
$ TZ=America/Chicago python seconds_to_object.py
```

The locale example in `object_to_string.py` needs the Chinese (Hong Kong) locale installed. Its name depends on your platform, for example `zh_HK` on macOS and `zh_HK.UTF-8` on Linux.
