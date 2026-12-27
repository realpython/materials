# How to Read User Input From the Keyboard in Python

This folder provides the code examples for the Real Python tutorial [How to Read User Input From the Keyboard in Python](https://realpython.com/python-keyboard-input/).

## Setup

Create and activate a virtual environment, then install the pinned dependency, which `inputplus.py` and `banking_app.py` use:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

On Windows, activate the environment with `venv\Scripts\activate` instead.

## Usage

Run any script from your terminal, for example:

```console
(venv) $ python integer_input.py
```

Before you run `sensitive.py`, set the `ALLOWED_EMAILS` environment variable. On Linux and macOS, use this command:

```console
$ export ALLOWED_EMAILS=info@example.com
```

In Windows PowerShell, use this one:

```pscon
PS> $env:ALLOWED_EMAILS = "info@example.com"
```
