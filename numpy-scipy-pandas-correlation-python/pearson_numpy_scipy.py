"""Calculate Pearson's r and correlation matrices with NumPy and SciPy.

Covers the "Pearson Correlation: NumPy and SciPy Implementation" section
of https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import numpy as np
import scipy.stats

x = np.arange(10, 20)
y = np.array([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])

r, p = scipy.stats.pearsonr(x, y)
print(f"r = {r!r}")
print(f"p = {p!r}")
print("\nnp.corrcoef(x, y) =")
print(np.corrcoef(x, y))

# corrcoef() also accepts a single two-dimensional array. Each row is
# one feature.
xy = np.array(
    [
        [10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
        [2, 1, 4, 5, 8, 12, 18, 25, 96, 48],
    ]
)
print("\nnp.corrcoef(xy) =")
print(np.corrcoef(xy))

# With three rows, you get a 3x3 correlation matrix.
xyz = np.array(
    [
        [10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
        [2, 1, 4, 5, 8, 12, 18, 25, 96, 48],
        [5, 3, 2, 1, 0, -2, -8, -11, -15, -16],
    ]
)
print("\nnp.corrcoef(xyz) =")
print(np.corrcoef(xyz))

# Everything that depends on a feature with nan is nan.
arr_with_nan = np.array(
    [
        [0, 1, 2, 3],
        [2, 4, 1, 8],
        [2, 5, np.nan, 2],
    ]
)
print("\nnp.corrcoef(arr_with_nan) =")
print(np.corrcoef(arr_with_nan))

# rowvar=False treats the columns as features instead of the rows.
print("\nxyz.T =")
print(xyz.T)
print("\nnp.corrcoef(xyz.T, rowvar=False) =")
print(np.corrcoef(xyz.T, rowvar=False))
