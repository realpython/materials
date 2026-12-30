# Python Packages: Five Real Python Favorites

This folder provides the code examples for the Real Python tutorial [Python Packages: Five Real Python Favorites](https://realpython.com/python-packages/).

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code was tested with Python 3.15 and requires Python 3.11 or later.

## Usage

The scripts mirror the tutorial's sections:

| Section | File | Run it with |
| --- | --- | --- |
| `requests` | `create_github_repo.py` | `python create_github_repo.py` after filling in your GitHub username and token |
| `parse` | `parse_pep498.py` | `python parse_pep498.py` |
| `dateutil` | `dateutil_examples.py` | `python dateutil_examples.py` |
| `typer` | `command.py` | `python command.py one two three` |
| `typer` | `string_echo_sys.py` | `python string_echo_sys.py HELLO! --times 5` |
| `typer` | `string_echo_argparse.py` | `python string_echo_argparse.py HELLO! --times 5` |
| `typer` | `string_echo_typer.py` | `python string_echo_typer.py HELLO! --times 5` |

The `pudb` section doesn't need a script. Install `pudb`, set `PYTHONBREAKPOINT=pudb.set_trace`, and call `breakpoint()` anywhere in your own code to open the debugger.

The `create_github_repo.py` script creates a real repository on your GitHub account. Replace `YOUR_GITHUB_USERNAME` and `YOUR_GITHUB_TOKEN` with your username and a personal access token (classic) with the `repo` scope before you run it.
