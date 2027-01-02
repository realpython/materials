# What Are Python Wheels and Why Should You Care?

This folder contains the supporting materials for the Real Python tutorial [What Are Python Wheels and Why Should You Care?](https://realpython.com/python-wheels/).

It holds a minimal pure-Python project, `wheels-demo`, that you can build into a source distribution and a wheel, plus the GitHub Actions workflow from the tutorial.

| File | Tutorial section |
| --- | --- |
| `pyproject.toml` | Declaring Your Build Backend in `pyproject.toml` |
| `src/wheels_demo/__init__.py` | Building a Pure-Python Wheel |
| `.github/workflows/wheels.yml` | Building Wheels in Continuous Integration |

## Setup

Create and activate a virtual environment, then install the build tools used in the tutorial:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install build==1.6.1 twine==7.0.0 check-wheel-contents==0.6.3
```

You need Python 3.11 or later.

## Usage

Build the source distribution and the wheel from this folder:

```sh
(venv) $ python -m build
(venv) $ ls dist/
wheels_demo-1.0.0-py3-none-any.whl  wheels_demo-1.0.0.tar.gz
```

Then check the results and try the package out:

```sh
(venv) $ check-wheel-contents dist/*.whl
(venv) $ twine check dist/*
(venv) $ python -m pip install dist/*.whl
(venv) $ python -c "import wheels_demo; print(wheels_demo.spin())"
(o) (o) (o)
```

To use the workflow in your own project, copy `.github/workflows/wheels.yml` into your repository. It builds the distributions with `python -m build` whenever you create a GitHub release and uploads them as a workflow artifact.
