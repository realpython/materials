# Refactoring Python Applications for Simplicity

This folder provides the code examples for the Real Python tutorial [Refactoring Python Applications for Simplicity](https://realpython.com/python-refactoring/).

## Setup

The code requires Python 3.11 or later. Create and activate a virtual environment, then install the pinned tools:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

`radon` is pinned to 5.1.0 because `wily` 1.25.0 requires the 5.1 series.

## Usage

### Measuring Complexity

- `cyclomatic_example.py`: The example script that you analyze with `radon`. The `# fmt: off` line keeps the tutorial's layout, so the line numbers and metrics match the article.

```sh
(venv) $ radon cc cyclomatic_example.py -s
(venv) $ radon hal cyclomatic_example.py
(venv) $ radon mi cyclomatic_example.py -s
```

- `.pre-commit-config.yaml`: A `pre-commit` hook that runs `wily diff` on the files you commit. Copy it into your project, run `wily build <folder>` once, then run `pre-commit install`.

### Complexity Anti-Patterns

- `contains_errors.py`: The nested `contains_errors()` function and its flat, early-return refactoring
- `network_data.py`: The nested Tokyo Metro dictionary shared by the next two scripts
- `find_line.py`: Looks up a line by number with a list comprehension
- `network_query.py`: Runs the same queries with JMESPath
- `line_class.py`: The boilerplate `Line` and `Network` classes
- `line_dataclass.py`: `Line` as a data class
- `line_attrs.py`: `Line` with `attrs`, including a validator

Run any script directly:

```sh
(venv) $ python network_query.py
```
