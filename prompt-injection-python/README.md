# How to Defend a Python RAG App Against Prompt Injection

This folder provides the code examples for the Real Python tutorial [How to Defend a Python RAG App Against Prompt Injection](https://realpython.com/prompt-injection-python/)

## Folders

This folder contains two copies of the same uv project:

- `starter/` holds the undefended starter app that you'll harden as you follow the tutorial.
- `final/` holds the finished app with all four defense layers: escaped delimiters, a regex tripwire in `tripwire.py`, a stronger system prompt, and a canary check.

## Setup

Install [uv](https://docs.astral.sh/uv/), then change into either folder, install the project, and export your OpenAI API key:

```console
$ cd starter/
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

The `starter/src/acme_support/rag.py` module is the undefended starter app. From the `starter/` folder, run one attack to see it leak the canary:

```console
$ uv run attack policy
```

The tutorial walks you through adding each defense layer to `rag.py`, plus a new `tripwire.py` module. To compare your work with the finished app, run the same attacks from the `final/` folder.
