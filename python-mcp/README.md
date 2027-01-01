# Python MCP Server: Connect LLMs to Your Data

This folder contains the source code for [Python MCP Server: Connect LLMs to Your Data](https://realpython.com/python-mcp/).

## Setup

Create a new virtual environment, and run the following command to install Python MCP and the additional requirements for this project:

```console
(venv) $ python -m pip install "mcp[cli]==2.3.0" pytest-asyncio==1.5.0
```

You'll use [`pytest-asyncio`](https://realpython.com/pytest-python-testing/) to test your MCP server. With that, you've installed all the Python dependencies you'll need for this tutorial, and you're ready to dive into MCP!

## Usage

Once your environment is set up, you can run the MCP server with the following command:

```console
(venv) $ python main.py
```

In `tests/test_server.py`, you'll also want to change `SERVER_PATH` to the local path to your `main.py` file. See the tutorial for all the details on what's going on here, along with how to connect your server to Cursor's MCP client.
