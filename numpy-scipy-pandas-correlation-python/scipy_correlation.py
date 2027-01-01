"""Calculate Pearson's r, Spearman's rho, and Kendall's tau with SciPy.

Covers the "Example: SciPy Correlation Calculation" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import numpy as np
import scipy.stats

x = np.arange(10, 20)
y = np.array([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])

# Each function returns an object with the coefficient and the p-value.
print(scipy.stats.pearsonr(x, y))  # Pearson's r
print(scipy.stats.spearmanr(x, y))  # Spearman's rho
print(scipy.stats.kendalltau(x, y))  # Kendall's tau

# You can index the result objects like tuples...
print("\nIndexing:")
print(scipy.stats.pearsonr(x, y)[0])  # Pearson's r
print(scipy.stats.spearmanr(x, y)[0])  # Spearman's rho
print(scipy.stats.kendalltau(x, y)[0])  # Kendall's tau

# ...or use dot notation with .statistic and .pvalue.
print("\nDot notation:")
print(scipy.stats.pearsonr(x, y).statistic)  # Pearson's r
print(scipy.stats.spearmanr(x, y).statistic)  # Spearman's rho
print(scipy.stats.kendalltau(x, y).statistic)  # Kendall's tau

# You can also unpack the coefficient and the p-value at the same time.
print("\nUnpacking:")
r, p = scipy.stats.pearsonr(x, y)
print(f"r = {r!r}")
print(f"p = {p!r}")
