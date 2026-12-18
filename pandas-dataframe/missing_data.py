"""Calculating with, filling, and deleting missing data."""

import numpy as np
import pandas as pd

df_ = pd.DataFrame({"x": [1, 2, np.nan, 4]})
print(df_)

# Calculating with missing data
print(df_.mean())
print(df_.mean(skipna=False))

# Filling missing data
print(df_.fillna(value=0))
print(df_.ffill())
print(df_.bfill())
print(df_.interpolate())

# Deleting rows and columns with missing data
print(df_.dropna())
