# The pandas DataFrame: Make Working With Data Delightful

This folder provides the code examples for the Real Python tutorial [The pandas DataFrame: Make Working With Data Delightful](https://realpython.com/pandas-dataframe/).

## Setup

You'll need Python 3.12 or later. Consider creating a [Python virtual environment](https://realpython.com/python-virtual-environments-a-primer/) before installing the dependencies:

```console
$ python3 -m venv .venv/ --prompt pandas-dataframe
$ source .venv/bin/activate
(pandas-dataframe) $ python -m pip install -r requirements.txt
```

## Usage

Run the scripts from inside this folder, since they import the shared example data from `candidates.py` and `temperatures.py`:

```console
(pandas-dataframe) $ python introducing_dataframe.py
```

Each script holds the code from one part of the tutorial. The examples that the tutorial shows at the interactive prompt are `print()` calls here, in the same order as the article:

| File | Tutorial section |
| --- | --- |
| `introducing_dataframe.py` | Introducing the pandas DataFrame |
| `creating_dataframe.py` | Creating a pandas DataFrame |
| `retrieving_labels_and_data.py` | Retrieving Labels and Data |
| `accessing_and_modifying_data.py` | Accessing and Modifying Data |
| `inserting_and_deleting_data.py` | Inserting and Deleting Data |
| `arithmetic_and_numpy.py` | Applying Arithmetic Operations, Applying NumPy and SciPy Functions |
| `sorting_and_filtering.py` | Sorting a pandas DataFrame, Filtering Data |
| `statistics.py` | Determining Data Statistics |
| `missing_data.py` | Handling Missing Data |
| `iterating.py` | Iterating Over a pandas DataFrame |
| `time_series.py` | Working With Time Series |
| `plotting.py` | Plotting With pandas DataFrames |

Two modules hold the example data shared between the scripts:

| File | Description |
| --- | --- |
| `candidates.py` | The job candidates' names, cities, ages, and test scores, plus helpers that rebuild the DataFrame at the point where a section starts. |
| `temperatures.py` | Hourly temperatures for one day, used by the time-series and plotting examples. |

Running `creating_dataframe.py` writes `data.csv`, and running `plotting.py` writes `temperatures.png` to this folder. The plotting script opens Matplotlib windows with `plt.show()`, so close each window to continue.
