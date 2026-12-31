# Pydantic AI: Build Type-Safe LLM Agents in Python

This folder provides the code examples for the Real Python tutorial [Pydantic AI: Build Type-Safe LLM Agents in Python](https://realpython.com/pydantic-ai/).

## Setup

The code requires Python 3.11 or later. Create and activate a virtual environment, then install the dependencies:

```console
(venv) $ python -m pip install -r requirements.txt
```

You'll also need a Google API key, which you can get from [Google AI Studio](https://aistudio.google.com/docs/api-key). Set it as an environment variable:

```console
(venv) $ export GOOGLE_API_KEY="your-api-key-here"
```

## Usage

Run any of the scripts:

- `first_agent.py`: a minimal agent
- `city.py`: an agent that returns structured output
- `cats.py`: an agent with a tool that calls TheCatAPI
- `users.py`: an agent with an injected dependency

```console
(venv) $ python first_agent.py
```
