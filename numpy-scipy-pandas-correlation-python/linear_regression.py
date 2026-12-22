"""Perform linear regression with SciPy and read Pearson's r from it.

Covers the "Linear Regression: SciPy Implementation" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import numpy as np
import scipy.stats

x = np.arange(10, 20)
y = np.array([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])

# linregress() takes two arrays of the same length.
result = scipy.stats.linregress(x, y)
print("scipy.stats.linregress(x, y):")
print(f"  slope            = {result.slope!r}")
print(f"  intercept        = {result.intercept!r}")
print(f"  rvalue           = {result.rvalue!r}")
print(f"  pvalue           = {result.pvalue!r}")
print(f"  stderr           = {result.stderr!r}")
print(f"  intercept_stderr = {result.intercept_stderr!r}")

# A two-dimensional array with two rows holds the same data. Unpack it
# to pass its rows as separate arguments.
xy = np.array(
    [
        [10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
        [2, 1, 4, 5, 8, 12, 18, 25, 96, 48],
    ]
)
print("\nscipy.stats.linregress(*xy):")
print(scipy.stats.linregress(*xy))

# The transpose has ten rows and two columns, so pass its columns.
print("\nxy.T =")
print(xy.T)
print("\nscipy.stats.linregress(xy.T[:, 0], xy.T[:, 1]):")
print(scipy.stats.linregress(xy.T[:, 0], xy.T[:, 1]))

# Missing values make every result nan.
print("\nWith a nan value in the data:")
print(scipy.stats.linregress(np.arange(3), np.array([2, np.nan, 5])))
