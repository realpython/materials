# Getting Started With Testing in Python

This folder contains the sample code for the Real Python tutorial [Getting Started With Testing in Python](https://realpython.com/python-testing/).

## Setup

Create and activate a virtual environment, then install the pinned tools used in the tutorial:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The tutorial was tested with Python 3.14. The `unittest` examples only need the standard library, while `black` and `bandit` need Python 3.10 or later, and `tox` and `flake8` need Python 3.11 or later.

## Usage

The files follow the order of the tutorial:

- `test_sum.py` and `test_sum_2.py`: plain `assert` scripts (`test_sum_2.py` fails on purpose)
- `test_sum_unittest.py`: the same checks as a `unittest` test case (`test_sum_tuple()` fails on purpose)
- `test_sum_pytest.py`: the same checks as `pytest` test functions
- `my_sum/`: the package under test
- `test.py`: the final test case for `my_sum.sum()`, including the intentionally failing `Fraction` test and the `.assertRaises()` test
- `tox.ini`: a Tox configuration that runs `python -m unittest discover` on Python 3.13 and 3.14
- `.github/workflows/tests.yml`: the GitHub Actions workflow. Copy it to the `.github/workflows/` folder at the root of your own repository to use it.
- `test_bench.py` and `timeit_example.py`: the benchmarking examples

Run the tests with any of the runners from the tutorial:

```sh
(venv) $ python test_sum.py
(venv) $ python -m unittest -v test
(venv) $ python -m nose2 test_sum_unittest
(venv) $ python -m pytest test_sum_pytest.py
(venv) $ python -m pytest test_bench.py
(venv) $ flake8 test.py
(venv) $ bandit -r my_sum
(venv) $ tox
```

Several tests fail on purpose so that you can read the failure output, as the tutorial explains. The files are formatted with the repository's code style, so `black` and `flake8` may report less than the tutorial shows for its unformatted `test.py`.
