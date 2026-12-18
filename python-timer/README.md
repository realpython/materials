# Python Timer Functions: Three Ways to Monitor Your Code

This folder contains the sample code for the Real Python tutorial [Python Timer Functions: Three Ways to Monitor Your Code](https://realpython.com/python-timer/).

The scripts follow the tutorial's example of timing how long it takes to download the latest tutorial from Real Python:

- `timer.py`: the final `Timer` class, which works as a class, a context manager, and a decorator
- `latest_tutorial.py`: the example without any timing
- `latest_tutorial_perf_counter.py`: timing with `time.perf_counter()` directly
- `latest_tutorial_class.py`: timing with `Timer` as a class
- `latest_tutorial_context_manager.py`: timing with `Timer` as a context manager
- `latest_tutorial_decorator.py`: timing with `Timer` as a decorator
- `latest_tutorials.py`: accumulating the download time of ten tutorials with a named timer
- `latest_tutorial_codetiming.py`: the same decorator example using `Timer` from the `codetiming` package on PyPI

## Setup

You need Python 3.9 or later. Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run any of the scripts to download the latest tutorial and see how long it took:

```sh
(venv) $ python latest_tutorial_decorator.py
# Python Timer Functions: Three Ways to Monitor Your Code

[ ... ]
Elapsed time: 0.5414 seconds
```

To find where the time goes, profile a script with `cProfile` and browse the results with `pstats`:

```sh
(venv) $ python -m cProfile -o latest_tutorial.prof latest_tutorial.py
(venv) $ python -m pstats latest_tutorial.prof
```
