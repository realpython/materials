"""Check whether arrays can be broadcast together, two ways."""

import numpy as np


def can_broadcast(*arrays) -> bool:
    arrays = [np.atleast_1d(arr) for arr in arrays]
    if len(set(arr.shape for arr in arrays)) == 1:
        return True
    if len(set((arr.ndim) for arr in arrays)) == 1:
        return True
    maxdim = max(arr.ndim for arr in arrays)
    shapes = np.array(
        [(1,) * (maxdim - arr.ndim) + arr.shape for arr in arrays]
    )
    masked = np.ma.masked_where(shapes == 1, shapes)
    return np.all(masked.ptp(axis=0) == 0)


def can_broadcast_shortcut(*arrays) -> bool:
    try:
        np.broadcast(*arrays)
        return True
    except ValueError:
        return False


np.random.seed(444)

a = np.sin(np.arange(10)[:, None])
b = np.random.randn(1, 10)
c = np.full_like(a, 10)
d = 8

# NumPy first converts scalars to arrays with one element
arrays = [np.atleast_1d(arr) for arr in (a, b, c, d)]
for arr in arrays:
    print(arr.shape)

# Criterion #1: all arrays have the same shape
print(len(set(arr.shape for arr in arrays)) == 1)

# Criterion #2: all arrays have the same number of dimensions
print(len(set((arr.ndim) for arr in arrays)) == 1)

# Criterion #3: prepend ones to each shape until all have equal dimension
maxdim = max(arr.ndim for arr in arrays)  # Maximum dimensionality
shapes = np.array([(1,) * (maxdim - arr.ndim) + arr.shape for arr in arrays])
print(shapes)

masked = np.ma.masked_where(shapes == 1, shapes)
print(np.all(masked.ptp(axis=0) == 0))  # ptp: max - min

print(can_broadcast(a, b, c, d))
print(can_broadcast_shortcut(a, b, c, d))
