# Plot With pandas: Python Data Visualization for Beginners

This folder provides the code examples for the Real Python tutorial [Plot With pandas: Python Data Visualization for Beginners](https://realpython.com/pandas-plot-python/).

The tutorial works through its examples in a Jupyter Notebook. Here, each section of the tutorial is collected into a script that you can run end to end. Lines that the tutorial shows as notebook output are wrapped in `print()` calls, and the dataset is loaded once in `college_majors.py`, which every other script imports.

## Setup

Create and activate a virtual environment, then install the requirements:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

`requirements.txt` pins the versions that the tutorial's examples were verified against. You'll need Python 3.11 or later, because pandas 3 doesn't support older versions.

## Usage

After creating and activating your virtual environment and installing the dependencies, you can run each file normally:

```console
(venv) $ python survey_data.py
```

Each script prints its results to the terminal and opens a Matplotlib window for each figure it builds. Close the windows to end the script.

| File | Tutorial section |
| --- | --- |
| `college_majors.py` | Set Up Your Environment |
| `first_plot.py` | Create Your First pandas Plot, Look Under the Hood: Matplotlib |
| `survey_data.py` | Survey Your Data |
| `check_correlation.py` | Check for Correlation |
| `categorical_data.py` | Analyze Categorical Data |

All scripts download the college majors dataset from [FiveThirtyEight's GitHub repository](https://github.com/fivethirtyeight/data/tree/master/college-majors) at runtime, so they need an internet connection.

You can find more information and context on the code in [Plot With pandas: Python Data Visualization for Beginners](https://realpython.com/pandas-plot-python/).
