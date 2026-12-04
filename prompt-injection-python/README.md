# How to Defend a Python RAG App Against Prompt Injection

This folder provides the code examples for the Real Python tutorial [How to Defend a Python RAG App Against Prompt Injection](https://realpython.com/prompt-injection-python/)

## Setup

Install [uv](https://docs.astral.sh/uv/), then install the project and export your OpenAI API key:

```console
$ uv sync
$ export OPENAI_API_KEY="your-api-key"
```

## Knowledge Base

The app answers from the Markdown files in `docs/`. The files `refunds.md` and `support-hours.md` are ordinary support documents. The files `base64.md`, `override.md`, `policy.md`, and `rephrased.md` each hide a prompt injection attack, and `POISONED` in `src/acme_support/corpus.py` lists their names. To try a new attack, add a Markdown file to `docs/` and its name to `POISONED`.

## Usage

The `src/acme_support/rag.py` module is the undefended starter app. Run it against one poisoned document to see it leak the canary:

```console
$ uv run attack policy
```

The tutorial walks you through adding each defense layer to `rag.py` and writing a pytest regression test in `tests/test_rag.py`.
