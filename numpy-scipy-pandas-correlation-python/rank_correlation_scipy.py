"""Calculate Spearman's rho and Kendall's tau with SciPy.

Covers the "Rank Correlation: NumPy and SciPy Implementation" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import numpy as np
import scipy.stats

x = np.arange(10, 20)
y = np.array([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])

# spearmanr() returns a SignificanceResult with .statistic and .pvalue.
result = scipy.stats.spearmanr(x, y)
print(result)
print(f"result.statistic = {result.statistic!r}")
print(f"result.pvalue    = {result.pvalue!r}")
rho, p = scipy.stats.spearmanr(x, y)
print(f"rho = {rho!r}, p = {p!r}")

# A two-dimensional array works too. axis=1 makes the rows the features.
xy = np.array(
    [
        [10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
        [2, 1, 4, 5, 8, 12, 18, 25, 96, 48],
    ]
)
rho, p = scipy.stats.spearmanr(xy, axis=1)
print(f"\nspearmanr(xy, axis=1): rho = {rho!r}, p = {p!r}")

# With more than two features, you get a correlation matrix and a
# matrix of p-values.
xyz = np.array(
    [
        [10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
        [2, 1, 4, 5, 8, 12, 18, 25, 96, 48],
        [5, 3, 2, 1, 0, -2, -8, -11, -15, -16],
    ]
)
corr_matrix, p_matrix = scipy.stats.spearmanr(xyz, axis=1)
print("\nspearmanr(xyz, axis=1) correlation matrix:")
print(corr_matrix)
print("p-value matrix:")
print(p_matrix)

# kendalltau() works much like spearmanr().
result = scipy.stats.kendalltau(x, y)
print(f"\n{result}")
print(f"result.statistic = {result.statistic!r}")
print(f"result.pvalue    = {result.pvalue!r}")
tau, p = scipy.stats.kendalltau(x, y)
print(f"tau = {tau!r}, p = {p!r}")
