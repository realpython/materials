# Python Command-Line Arguments

This folder provides the code examples for the Real Python tutorial [Python Command-Line Arguments](https://realpython.com/python-command-line-arguments/).

## Setup

Create and activate a virtual environment, then install the pinned requirements:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code requires Python 3.10 or later. Only `seq_click.py` and `seq_prompt.py` need the third-party packages. Every other script runs on the standard library alone.

## Usage

The tutorial builds simplified versions of two Unix utilities, `sha1sum` and `seq`, to explore how Python receives and parses command-line arguments. Each script matches a code block in the tutorial.

| Script | Tutorial section |
| --- | --- |
| `main.c`, `main.py` | The C Legacy (`gcc -o main main.c`, then `./main` or `python main.py un deux`) |
| `argv.py`, `reverse.py`, `argv_pop.py`, `argv_var_pop.py`, `reverse_exc.py` | The `sys.argv` Array |
| `sha1sum.py`, `sha1sum_bytes.py` | Calculating the `sha1sum` |
| `cul.py` | A Few Methods for Parsing Python Command-Line Arguments |
| `seq_regex.py` | Regular Expressions |
| `sha1sum_file.py`, `main_win.py` | File Handling |
| `sha1sum_stdin.py` | Standard Input |
| `zen_sort_debug.py`, `zen_sort_stderr.py` | Standard Output and Standard Error |
| `seq_parse.py` | Custom Parsers |
| `val_type_dc.py`, `val_type_nt.py` | Type Validation With Python Data Classes (`val_type_nt.py` is the `NamedTuple` variant) |
| `sha1sum_val.py` | Custom Validation |
| `sha1sum_argparse.py` | `argparse` |
| `seq_getopt.py` | `getopt` |
| `seq_click.py` | Click |
| `seq_prompt.py` | Python Prompt Toolkit |

For example, to print a sequence with a custom separator:

```sh
(venv) $ python seq_click.py -s , 1 10
1,2,3,4,5,6,7,8,9,10
```

To hash the files in this folder, mirroring the `sha1sum` utility:

```sh
(venv) $ python sha1sum_argparse.py main.c main.py
```

The scripts that read from standard input, such as `sha1sum_stdin.py`, wait for you to type text and press Ctrl+D (Ctrl+Z on Windows) when you run them without arguments.
