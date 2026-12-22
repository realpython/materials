"""Broadcast arrays of different shapes against each other."""

import numpy as np

np.set_printoptions(precision=4)
np.random.seed(444)

a = np.array([1.5, 2.5, 3.5])
b = np.array([10.0, 5.0, 1.0])
print(a / b)

sample = np.random.normal(loc=[2.0, 20.0], scale=[1.0, 3.5], size=(3, 2))
print(sample)

# Subtract the column-wise means
mu = sample.mean(axis=0)
print(mu)
print("sample:", sample.shape, "| means:", mu.shape)
print(sample - mu)

# Standardize each column
print((sample - sample.mean(axis=0)) / sample.std(axis=0))

# Row-wise minimums need an extra axis to broadcast
try:
    sample - sample.min(axis=1)
except ValueError as error:
    print(f"ValueError: {error}")

print(sample.min(axis=1)[:, None])  # 3 minimums across 3 rows
print(sample - sample.min(axis=1)[:, None])
