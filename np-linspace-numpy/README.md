# np.linspace(): Create Evenly or Non-Evenly Spaced Arrays

This folder contains the sample code that accompanies the Real Python
tutorial [np.linspace(): Create Evenly or Non-Evenly Spaced Arrays](https://realpython.com/np-linspace-numpy/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then
install the requirements:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script is self-contained and mirrors one section of the tutorial:

| Script | Tutorial section |
| --- | --- |
| `linspace_basics.py` | Using `np.linspace()` and its `start`, `stop`, and `num` parameters |
| `other_ranges.py` | Using `range()`, list comprehensions, and `np.arange()` |
| `linspace_parameters.py` | The `dtype`, `endpoint`, `retstep`, and `axis` parameters |
| `conveyor_belt.py` | Example: A food production conveyor belt |
| `math_function.py` | Mathematical functions with `np.linspace()` |
| `traveling_waves.py` | Example: Superimposing traveling waves |
| `gaussian_2d.py` | Two-dimensional mathematical functions |
| `disk_mask.py` | A binary disk-shaped mask |
| `nonlinear_ranges.py` | Logarithmic spaces and other nonlinear ranges |
| `orbiting_planet.py` | Example: Simulation of an orbiting planet |

Run any script with Python:

```console
(venv) $ python conveyor_belt.py
```

The plotting scripts open Matplotlib windows. `orbiting_planet.py` also saves
the animation as `orbiting_planet_simulation.gif` in the current directory
after you close the window.
