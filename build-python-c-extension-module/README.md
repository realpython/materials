# Building a Python C Extension Module

This folder contains the sample code for the Real Python tutorial [Building a Python C Extension Module](https://realpython.com/build-python-c-extension-module/).

## Files

- `write_file.c`: the plain C program that calls `fputs()`
- `fputsmodule.c`: the finished `fputs` extension module, with the custom `StringTooShortError` exception, the `fopen()` error check, and the `FPUTS_FLAG` and `FPUTS_MACRO` constants
- `setup.py`: the `setuptools` build script for the module
- `fputs_demo.py`: the REPL examples from the tutorial as a script
- `test_fputs.py`: the `pytest` test for the module

## Setup

You need Python 3.10 or later, a C compiler, and the Python development headers. On Debian and Ubuntu, install `build-essential` and `python3-dev`. On Fedora, install `gcc` and `python3-devel`. On macOS, run `xcode-select --install`.

Create and activate a virtual environment, then build and install the module from this folder:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install .
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Compile and run the plain C program:

```console
$ gcc write_file.c -o write_file
$ ./write_file
$ cat write.txt
Real Python!
```

Run the examples:

```console
(venv) $ python fputs_demo.py
'Python interface for the fputs C library function'
'fputs'
1
Real Python!
64
256
StringTooShortError: String length must be greater than 10
FileNotFoundError: [Errno 2] No such file or directory: '/nonexistent/write.txt'
```

Run the test:

```console
(venv) $ pytest -q
```
