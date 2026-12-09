# Pointers in Python: What's the Point?

This folder provides the code examples for the Real Python tutorial [Pointers in Python: What's the Point?](https://realpython.com/pointers-in-python/).

## Files

- `main.c`: The C program that passes a pointer to `add_one()` and prints `y` before and after.
- `add.c`: The `add_one()` C function that you compile into the `libadd1.so` shared library.
- `mutable_pointers.py`: Simulates pointers with a one-element `list` and a `dict` counter.
- `metrics.py`: The `Metrics` class that wraps a `dict` behind properties and increment methods.
- `add_one.py`: Loads `libadd1.so` with `ctypes` and calls `add_one()` with a real pointer.

## Setup

The Python scripts use only the standard library, so there's nothing to install. The C examples need a C compiler such as GCC. The commands below were tested on Linux.

## Usage

Compile and run the C program:

```sh
$ gcc -Wall -Werror main.c -o main
$ ./main
y = 2337
y = 2338
```

Run the pointer simulations:

```sh
$ python mutable_pointers.py
y[0] = 2338
TypeError: 'tuple' object does not support item assignment
counters['func_calls'] = 2

$ python metrics.py
metrics.func_calls = 0
metrics.cat_pictures_served = 0
metrics.func_calls = 2
```

Build the shared library, then call it through `ctypes`:

```sh
$ gcc -c -Wall -Werror -fpic add.c
$ gcc -shared -o libadd1.so add.o
$ python add_one.py
ctypes.ArgumentError: argument 1: TypeError: expected LP_c_int instance instead of int
c_int(0)
c_int(1)
```

## Requirements

The code was tested with Python 3.15 and GCC 13 on Ubuntu 24.04. The scripts use f-string `=` specifiers, so they need Python 3.8 or later.
