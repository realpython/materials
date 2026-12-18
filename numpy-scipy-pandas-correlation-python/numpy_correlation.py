"""Calculate Pearson's r with NumPy.

Covers the "Example: NumPy Correlation Calculation" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import numpy as np

x = np.arange(10, 20)
y = np.array([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])
print(f"x = {x!r}")
print(f"y = {y!r}")

# corrcoef() returns the correlation matrix. The values on the main
# diagonal are always 1, and the off-diagonal values are Pearson's r.
r = np.corrcoef(x, y)
print("\nnp.corrcoef(x, y) =")
print(r)
print(f"r[0, 1] = {r[0, 1]!r}")
print(f"r[1, 0] = {r[1, 0]!r}")
