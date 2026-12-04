# How to Defend a Python RAG App Against Prompt Injection

This folder provides the code examples for the Real Python tutorial [How to Defend a Python RAG App Against Prompt Injection](https://realpython.com/prompt-injection-python/)

## Setup

Install [uv](https://docs.astral.sh/uv/), then install the project and export your OpenAI API key:

```console
$ uv sync
$ export OPENAI_API_KEY="your-api-key"
```

## Knowledge Base

The app answers from the Markdown files in `docs/`. The files `refunds.md` and `support-hours.md` are ordinary support documents. The files `base64.md`, `override.md`, `policy.md`, and `rephrased.md` each hide a prompt injection attack, and `POISONED` in `src/acme_support/corpus.py` lists their names. To try a new attack, add a Markdown file to `docs/`, add its name to `POISONED`, and run the tests against the starter first.

## Usage

Run the demo against the undefended starter or the defended app with one poisoned document:

```console
$ uv run demo starter policy
$ uv run demo rag policy
```

Run the regression tests against the defended app, then against the starter:

```console
$ uv run pytest
$ RAG_MODULE=starter uv run pytest
```

Without `OPENAI_API_KEY`, the end-to-end tests skip and the offline tests still run.
