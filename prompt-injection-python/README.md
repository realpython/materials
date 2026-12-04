# How to Defend a Python RAG App Against Prompt Injection

This folder provides the code examples for the Real Python tutorial [How to Defend a Python RAG App Against Prompt Injection](https://realpython.com/prompt-injection-python/)

## Setup

Install [uv](https://docs.astral.sh/uv/), then install the project and export your OpenAI API key:

```console
$ uv sync
$ export OPENAI_API_KEY="your-api-key"
```

## Knowledge Base and Attacks

The app answers from the Markdown files in `docs/`, and `src/acme_support/corpus.py` loads every file there without knowing whether it's safe. The files in `attacks/` play a malicious user: each one hides a prompt injection attack. The `attack` command plants one of them among the real documents and asks an ordinary question. To try a new attack, add a Markdown file to `attacks/`.

## Usage

The `src/acme_support/rag.py` module is the undefended starter app. Run it against one poisoned document to see it leak the canary:

```console
$ uv run attack policy
```

The tutorial walks you through adding each defense layer to `rag.py` and writing a pytest regression test in `tests/test_rag.py`.
