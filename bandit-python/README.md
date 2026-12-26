# Hardening AI-Generated Python Code With Bandit and Ruff

Starter code for the Real Python guide [Hardening AI-Generated Python Code With Bandit and Ruff](https://realpython.com/bandit-python/).

- `helpers.py`: the starter module, a set of AI-written helpers with common security issues
- `pyproject.toml`: the project and its pinned dependencies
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

In the guide, Claude Code fixes `helpers.py` in place while you review each change. The `[tool.ruff]` table at the end of `pyproject.toml` only keeps the materials repository's linter off the starter code, and Step 1 of the guide replaces it.

The workflow in `.github/workflows/` runs only after you copy it into your own repository.
