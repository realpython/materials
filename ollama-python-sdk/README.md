# How to Integrate Local LLMs With Ollama and Python

This folder provides the code examples for the Real Python tutorial [How to Integrate Local LLMs With Ollama and Python](https://realpython.com/ollama-python/).

## Setup

You need Python 3.8 or later and a running [Ollama](https://ollama.com/download) installation. Create and activate a virtual environment, then install the Ollama Python SDK:

```console
(venv) $ python -m pip install -r requirements.txt
```

Pull the models that the examples use:

```console
$ ollama pull llama3.2:latest
$ ollama pull codellama:latest
```

## Usage

Run any of the scripts while Ollama is running:

```console
(venv) $ python chat.py
```

- `chat.py`: Send a single chat message.
- `chat_context.py`: Keep the conversation context across messages.
- `streams.py`: Stream the model's response.
- `generate_text.py`: Generate text from a one-shot prompt.
- `generate_code.py`: Generate Python code with Code Llama.
- `tool_calling.py`: Let the model call a Python function.
