"""Calculate Pearson's r with pandas Series and DataFrame objects.

Covers the "Pearson Correlation: pandas Implementation" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import numpy as np
import pandas as pd

x = pd.Series(range(10, 20))
y = pd.Series([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])
z = pd.Series([5, 3, 2, 1, 0, -2, -8, -11, -15, -16])
xy = pd.DataFrame({"x-values": x, "y-values": y})
xyz = pd.DataFrame({"x-values": x, "y-values": y, "z-values": z})
print("xy =")
print(xy)
print("\nxyz =")
print(xyz)

# .corr() on two Series objects returns a single coefficient.
print(f"\nx.corr(y) = {x.corr(y)!r}")

# .corr() excludes the observations that contain nan values.
u, u_with_nan = pd.Series([1, 2, 3]), pd.Series([1, 2, np.nan, 3])
v, w = pd.Series([1, 4, 8]), pd.Series([1, 4, 154, 8])
print(f"u.corr(v) =          {u.corr(v)!r}")
print(f"u_with_nan.corr(w) = {u_with_nan.corr(w)!r}")

# .corr() on a DataFrame returns the correlation matrix of its columns.
corr_matrix = xy.corr()
print("\nxy.corr() =")
print(corr_matrix)
by_label = corr_matrix.at["x-values", "y-values"]
by_position = corr_matrix.iat[0, 1]
print(f'corr_matrix.at["x-values", "y-values"] = {by_label!r}')
print(f"corr_matrix.iat[0, 1] =                 {by_position!r}")
print("\nxyz.corr() =")
print(xyz.corr())

# .corrwith() correlates the columns of a DataFrame with another object.
print("\nxy.corrwith(z) =")
print(xy.corrwith(z))
