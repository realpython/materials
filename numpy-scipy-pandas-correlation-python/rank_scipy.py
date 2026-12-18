"""Determine the rank of each value in an array with SciPy and NumPy.

Covers the "Rank: SciPy Implementation" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import numpy as np
import scipy.stats

x = np.arange(10, 20)
y = np.array([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])
z = np.array([5, 3, 2, 1, 0, -2, -8, -11, -15, -16])

print(f"rankdata(x) = {scipy.stats.rankdata(x)!r}")
print(f"rankdata(y) = {scipy.stats.rankdata(y)!r}")
print(f"rankdata(z) = {scipy.stats.rankdata(z)!r}")

# Ties get the average of their ranks by default.
print(f"\nrankdata([8, 2, 0, 2]) = {scipy.stats.rankdata([8, 2, 0, 2])!r}")

# rankdata() propagates nan by default. Use nan_policy="omit" to rank
# the other values and keep nan in place of the missing one.
ranks = scipy.stats.rankdata([8, np.nan, 0, 2], nan_policy="omit")
print(f'rankdata([8, nan, 0, 2], nan_policy="omit") = {ranks!r}')

# np.argsort() gives zero-based ranks.
print(f"\nnp.argsort(y) + 1 = {np.argsort(y) + 1!r}")
