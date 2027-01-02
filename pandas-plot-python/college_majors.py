"""Load the college majors dataset used throughout the tutorial.

Covers the "Set Up Your Environment" section of
https://realpython.com/pandas-plot-python/

The dataset is downloaded from FiveThirtyEight's GitHub repository at
runtime, so this module needs an internet connection.
"""

import pandas as pd

download_url = (
    "https://raw.githubusercontent.com/fivethirtyeight/"
    "data/master/college-majors/recent-grads.csv"
)
df = pd.read_csv(download_url)

if __name__ == "__main__":
    print(type(df))
    pd.set_option("display.max_columns", None)
    print(df.head())
