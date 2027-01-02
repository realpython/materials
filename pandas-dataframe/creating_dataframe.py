"""Creating a pandas DataFrame from dictionaries, lists, arrays, and files."""

import numpy as np
import pandas as pd

from candidates import create_candidates

# With dictionaries
d = {"x": [1, 2, 3], "y": np.array([2, 4, 8]), "z": 100}
print(pd.DataFrame(d))
print(pd.DataFrame(d, index=[100, 200, 300], columns=["z", "y", "x"]))

# With lists
l = [  # noqa: E741
    {"x": 1, "y": 2, "z": 100},
    {"x": 2, "y": 4, "z": 100},
    {"x": 3, "y": 8, "z": 100},
]
print(pd.DataFrame(l))

l = [[1, 2, 100], [2, 4, 100], [3, 8, 100]]  # noqa: E741
print(pd.DataFrame(l, columns=["x", "y", "z"]))

# With NumPy arrays
arr = np.array([[1, 2, 100], [2, 4, 100], [3, 8, 100]])
df_ = pd.DataFrame(arr, columns=["x", "y", "z"])
print(df_)

df_ = pd.DataFrame(arr, columns=["x", "y", "z"], copy=False)
arr[0, 0] = 1000
print(df_)

# From files
df = create_candidates()
df.to_csv("data.csv")
print(pd.read_csv("data.csv", index_col=0))
