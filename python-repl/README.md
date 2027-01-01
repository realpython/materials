# The Python Standard REPL: Try Out Code and Ideas Quickly

This folder provides the code examples for the Real Python tutorial [The Python Standard REPL: Try Out Code and Ideas Quickly](https://realpython.com/python-repl/).

## Setup

The code runs on Python 3.9 or later. The custom color theme in `.pythonstartup_v2` takes effect on Python 3.14 and later.

The startup file in `.pythonstartup_v1` uses Rich, which you can install into a virtual environment:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run the sample script and stay in the REPL to inspect its global variables:

```console
$ python -i sample.py
```

To practice reloading modules, start a REPL session in this folder and import `greeting`. Then, replace the content of `greeting.py` with the code from `greeting_upper.py` and call `importlib.reload(greeting)`.

To practice pasting multiline code into the REPL, copy the content of `greeting_input.py`.

To try a startup file, point the `PYTHONSTARTUP` environment variable to it before you start the REPL:

```console
$ PYTHONSTARTUP=.pythonstartup_v1 python
```
