# Python's zipapp: Build Executable Zip Applications

This folder provides the code examples for the Real Python tutorial [Python's zipapp: Build Executable Zip Applications](https://realpython.com/python-zipapp/).

The `realpython/` directory holds the source of the sample application. It contains the `reader` package from the [`realpython/reader`](https://github.com/realpython/reader) repository, with `__main__.py` moved to the root of the directory as described in the tutorial.

## Setup

You need Python 3.10 or later. Create and activate a virtual environment, then install the dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

On Python 3.10, this command also installs `tomli`, because `tomllib` joined the standard library in Python 3.11.

## Usage

Run the commands from inside this folder. The application downloads the Real Python feed, so you need an internet connection.

Each of the following commands creates `realpython.pyz`. You can build it with the command-line interface of `zipapp`:

```console
(venv) $ python -m zipapp realpython/ -o realpython.pyz -p "/usr/bin/env python3"
```

You can use the Python API of `zipapp`:

```console
(venv) $ python create_archive.py
```

You can also build the application manually with `zipfile`:

```console
(venv) $ python build_app.py
```

Then run the application:

```console
(venv) $ python realpython.pyz
```

To build a standalone application that bundles its dependencies, install them into a copy of the source directory first:

```console
(venv) $ cp -r realpython/ realpython_sa/
(venv) $ python -m pip install feedparser==6.0.14 html2text==2025.4.15 --target realpython_sa/
(venv) $ python -m zipapp realpython_sa/ -p "/usr/bin/env python3" -o realpython_sa.pyz -c
(venv) $ python realpython_sa.pyz
```

On Python 3.10, add `tomli==2.5.0` to the `pip install` command.

The requirements also include `pex` and `shiv`, the third-party tools that you explore at the end of the tutorial.
