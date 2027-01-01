# How to Review AI-Generated Python Code Efficiently

This folder provides the code examples for the Real Python tutorial [How to Review AI-Generated Python Code Efficiently](https://realpython.com/review-ai-generated-code/).

The files in `examples/` are deliberately flawed. Use them to practice your
reviews, and don't copy them into a real project.

## Setup

Create a virtual environment with Python 3.10 or later, then install the pinned
tools:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The `pyproject.toml` file holds the tutorial's configuration for Ruff, mypy,
and coverage.

## Usage

Run the automated checks from Step 2 on the examples:

```console
(venv) $ ruff check examples/*.py
(venv) $ mypy examples
(venv) $ bandit -r examples
```

Then read each file to find the issue that it demonstrates:

| File | What to review |
| --- | --- |
| `examples/auth.py` | Hardcoded secret |
| `examples/cli.py` | Class that mixes unrelated responsibilities |
| `examples/averages.py` | Off-by-one bug |
| `examples/config.py` | Swallowed error |
| `examples/users.py` | SQL injection |
| `examples/settings.py` | Made-up method |
| `examples/orders.py` | N+1 query |
| `examples/prices.py` | Blocking call in async code |
| `examples/rows.py` | Vague names |

You can run the examples to see most of these issues in action:

```console
(venv) $ python examples/averages.py
[1.5, 2.5]
```

The `settings.py` script fails with an `AttributeError` on purpose. The
`auth.py`, `cli.py`, and `prices.py` files only contain definitions, so they
don't print anything.
