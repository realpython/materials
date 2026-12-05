"""Getting and setting data with [], .loc[], .iloc[], .at[], and .iat[]."""

import numpy as np
import pandas as pd

from candidates import create_candidates

df = create_candidates()
df.index = np.arange(10, 17)

print(df["name"])
print(df.loc[10])

# Getting data with accessors
print(df.loc[10])
print(df.iloc[0])

print(df.loc[:, "city"])
print(df.iloc[:, 1])

print(df.loc[11:15, ["name", "city"]])
print(df.iloc[1:6, [0, 1]])

print(df.iloc[1:6:2, 0])
print(df.iloc[slice(1, 6, 2), 0])
print(df.iloc[np.s_[1:6:2], 0])
print(df.iloc[pd.IndexSlice[1:6:2], 0])

print(repr(df.at[12, "name"]))
print(repr(df.iat[2, 0]))

# Setting data with accessors
print(df.loc[:, "py-score"])
df.loc[:13, "py-score"] = [40, 50, 60, 70]
df.loc[14:, "py-score"] = 0
print(df["py-score"])

df.iloc[:, -1] = np.array([88.0, 79.0, 81.0, 80.0, 68.0, 61.0, 84.0])
print(df["py-score"])
