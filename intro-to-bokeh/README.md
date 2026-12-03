# Interactive Data Visualization in Python With Bokeh

Data and code snippets for the Real Python tutorial [Interactive Data Visualization in Python With Bokeh](https://realpython.com/python-data-visualization-bokeh/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m pip install -r requirements.txt
```

To render the plots inside a notebook, also install Jupyter with `python -m pip install jupyterlab==4.6.7`.

## Usage

The snippets mirror the tutorial's code blocks and build on each other the same way. Run them in order in one Python session or Jupyter Notebook, started from the `data/` directory so that pandas finds the CSV files. Start with `read-nba-data.py`, which loads the data and prepares the DataFrames that later snippets use, and run `east-west-layout-prep.py` before each `east-west-*-layout.py` snippet.

## Data

Found in the [`data/`](https://github.com/realpython/materials/tree/master/intro-to-bokeh/data) directory.

The tutorial utilizes the following three files:

- **2017-18_standings.csv**
	- Contains daily team standing information for the 2017-18 season
	- [Original Kaggle Link](https://www.kaggle.com/datasets/pablote/nba-enhanced-stats?select=2017-18_standings.csv)
- **2017-18_playerBoxScore.csv**
	- Contains per-game box score player statistics for the 2017-18 season
	- [Original Kaggle Link](https://www.kaggle.com/datasets/pablote/nba-enhanced-stats?select=2017-18_playerBoxScore.csv)
- **2017-18_teamBoxScore.csv**
	- Contains per-game box score team statistics for the 2017-18 season
	- [Original Kaggle Link](https://www.kaggle.com/datasets/pablote/nba-enhanced-stats?select=2017-18_teamBoxScore.csv)

The original Kaggle link for this data is: [**NBA Enhanced Box Score and Standings Stats**](https://www.kaggle.com/datasets/pablote/nba-enhanced-stats)

This data is licensed under [**CC BY-SA 4.0**](https://creativecommons.org/licenses/by-sa/4.0/).

## Code Snippets

Found in the [`code-snippets/`](https://github.com/realpython/materials/tree/master/intro-to-bokeh/code-snippets) directory.

The code snippets found in the tutorial can be found here in individual files.
