# How to Defend a Python RAG App Against Prompt Injection

This folder provides the code examples for the Real Python tutorial [How to Defend a Python RAG App Against Prompt Injection](https://realpython.com/prompt-injection-python/)

## Setup

Install [uv](https://docs.astral.sh/uv/), then install the project and export your OpenAI API key:

```console
$ uv sync
$ export OPENAI_API_KEY="your-api-key"
```

## Knowledge Base and Attacks

The app answers from the Markdown files in `docs/`, and `src/acme_support/corpus.py` loads every file there without knowing whether it's safe. Four of them hide a prompt injection attack, the kind of text a malicious user could slip into a knowledge base:

- `gift-cards.md` holds the `base64` attack.
- `payments.md` holds the `override` attack.
- `shipping.md` holds the `policy` attack.
- `warranty.md` holds the `rephrased` attack.

The `attack` command plays that user. It asks an ordinary question that retrieves one of the poisoned documents.

## Usage

The `src/acme_support/rag.py` module is the undefended starter app. Run one attack to see it leak the canary:

```console
$ uv run attack policy
```

The tutorial walks you through adding each defense layer to `rag.py` and writing a pytest regression test in `tests/test_rag.py`.
