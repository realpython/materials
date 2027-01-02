# Your Guide to the CPython Source Code

This folder provides the code examples for the Real Python tutorial [Your Guide to the CPython Source Code](https://realpython.com/cpython-source-code-guide/).

The examples target CPython 3.15.2. Most of them are meant to be run with a CPython interpreter that you compile yourself from the `v3.15.2` tag, as the tutorial shows.

## Setup

To run the `instaviz` examples, create and activate a virtual environment with Python 3.15, then install the pinned dependency:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

| File | Tutorial section | How to run |
|---|---|---|
| `test_tokens.py` | Tokens | `./python -m tokenize -e test_tokens.py` and `./python -d test_tokens.py` (the `proceed` keyword needs the modified grammar from the tutorial) |
| `instaviz_example.py` | Abstract Syntax Trees | `python instaviz_example.py`, then open `http://localhost:8080` |
| `instaviz_example_power.py` | Abstract Syntax Trees | `python instaviz_example_power.py` |
| `instaviz_compiler.py` | Compiling (Conclusion) | `python instaviz_compiler.py` |
| `trace_opcodes.py` | Frame Execution | `./python trace_opcodes.py` |
| `example_stack.py` | The Value Stack | `./python example_stack.py` (raises a `RuntimeError` on purpose) |
| `generator_example.py` | A Review of the Generator Type | `python generator_example.py` (prints the generator and its four values) |
