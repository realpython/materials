"""Aggregate along an axis: axis=0 collapses the rows."""

import numpy as np

arr = np.array([[1, 2, 3], [10, 20, 30]])
print(arr.sum(axis=0))
print(arr.sum(axis=1))
