# Hardening AI-Generated Python Code With Bandit and Ruff

Starter code for the Real Python guide [Hardening AI-Generated Python Code With Bandit and Ruff](https://realpython.com/bandit-python/).

- `helpers.py`: the starter module, a set of AI-written helpers with common security issues
- `pyproject.toml`: the project, its pinned dependencies, and the finished Bandit and Ruff settings
- `.pre-commit-config.yaml`: pre-commit hooks for Bandit and Ruff
- `.github/workflows/security.yml`: GitHub Actions workflow for your own repository

## Setup

Install [uv](https://docs.astral.sh/uv/), then create the virtual environment:

```sh
$ uv sync
$ source .venv/bin/activate
```

## Run

```sh
(.venv) $ bandit helpers.py
(.venv) $ ruff check --select S helpers.py
```

The guide has you copy `helpers.py` to `helpers_fixed.py` and fix the copy as you go. The `extend-exclude` line in `pyproject.toml` keeps Ruff from checking the starter module, so `ruff check .` covers only your own code.

The workflow in `.github/workflows/` runs only after you copy it into your own repository.
