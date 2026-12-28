# Hands-On Linear Programming: Optimization With Python

This folder contains the sample code for the Real Python tutorial [Hands-On Linear Programming: Optimization With Python](https://realpython.com/linear-programming-python/).

The tutorial builds its models step by step, partly in the REPL. Here, each example is collected into a script that you can run end to end.

## Setup

Create and activate a virtual environment, then install the requirements:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

`requirements.txt` pins the versions that the tutorial's examples were verified against, using Python 3.15. Python 3.12 or later is required because PuLP 4 doesn't support older versions. The `pulp[cbc]` requirement installs the `cbcbox` package, which provides the CBC solver that PuLP uses by default.

The GLPK example needs the GLPK solver installed on your system, for example with `brew install glpk` on macOS or `sudo apt install glpk-utils` on Debian and Ubuntu. See the tutorial for the other platforms.

## Usage

After creating and activating your virtual environment and installing the dependencies, you can run each script on its own:

```console
(venv) $ python scipy_small_problem.py
```

| File | Tutorial section |
| --- | --- |
| `scipy_small_problem.py` | Using SciPy: the small problem, with and without the equality constraint |
| `scipy_resource_allocation.py` | Using SciPy: the resource allocation problem |
| `pulp_small_problem.py` | Using PuLP: the small problem solved with CBC |
| `pulp_small_problem_glpk.py` | Using PuLP: the small problem solved with GLPK |
| `pulp_small_problem_integer.py` | Using PuLP: the small problem with an integer variable |
| `pulp_resource_allocation.py` | Using PuLP: the resource allocation problem |
| `pulp_resource_allocation_binary.py` | Using PuLP: the resource allocation problem with binary variables |

The PuLP scripts call `.solve()` without arguments, so CBC prints its log before the results. Pass `COIN_CMD(msg=False)` to `.solve()` if you'd rather keep the output quiet.
