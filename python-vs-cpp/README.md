# Python vs C++: Selecting the Right Tool for the Job

This folder contains the sample code for the Real Python tutorial [Python vs C++: Selecting the Right Tool for the Job](https://realpython.com/python-vs-cpp/).

## Setup

The Python scripts use only the standard library, so you don't need to install anything beyond Python itself. The code was tested on Python 3.15. Python 3.6 or later is required.

To try the type checking example, create and activate a virtual environment and install the pinned version of mypy:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The C++ program needs a compiler that supports C++11 or later, such as `g++` or `clang++`.

## Usage

Each script mirrors one part of the tutorial. The tutorial shows most of this code typed into the REPL, so the scripts print the values that the REPL would display.

| File | Tutorial section |
| --- | --- |
| `names_and_objects.py` | Variables and Pointers |
| `comprehensions.py` | Comprehensions |
| `odd_squares.cpp` | Comprehensions (the C++ version) |
| `builtin_algorithms.py` | Python's `std::algorithms` |
| `duck_test.py` | Duck Typing |
| `duck_test_typed.py` | Type Checking |
| `dunder_methods.py` | Operator Overloads vs Dunder Methods |
| `reference_counting.py` | Reference Counting Collector |

Run any script with Python from inside this folder, because `duck_test.py` and `duck_test_typed.py` read their own source file:

```console
(venv) $ python duck_test.py
```

Check the type hints with mypy. It reports the `read_ten(3)` call before the script ever runs:

```console
(venv) $ python -m mypy duck_test_typed.py
duck_test_typed.py:16: error: Argument 1 to "read_ten" has incompatible type "int"; expected "TextIO"  [arg-type]
Found 1 error in 1 file (checked 1 source file)
```

Compile and run the C++ program:

```console
$ g++ -std=c++11 -o odd_squares odd_squares.cpp
$ ./odd_squares
1 9
```
