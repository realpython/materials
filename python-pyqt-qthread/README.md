# Use PyQt's QThread to Prevent Freezing GUIs

This folder provides the code examples for the Real Python tutorial [Use PyQt's QThread to Prevent Freezing GUIs](https://realpython.com/python-pyqt-qthread/).

## Setup

You need Python 3.10 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script is a standalone PyQt6 application:

- `freezing_gui.py`: a GUI that freezes while it runs a long task in the main thread
- `responsive_gui.py`: the same GUI, now responsive because a `QThread` runs the task in a worker
- `qrunnable_example.py`: runs several tasks in the global `QThreadPool` with `QRunnable`
- `account_manager.py`: protects a shared bank account balance with `QMutex`

Run any of them from your terminal:

```console
(venv) $ python responsive_gui.py
```
