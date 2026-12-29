"""Create NumPy arrays, address their elements, and inspect their shape."""

import numpy as np

A = np.array([3, 7, 2, 4, 5])
B = np.array(((1, 4), (1, 5), (9, 2)))
print(f"A:\n{A!r}")
print(f"B:\n{B!r}")

# The numbers must be wrapped in a list or tuple
try:
    np.array(3, 7, 2, 4, 5)
except TypeError as error:
    print(f"TypeError: {error}")

print("\nAddressing elements:")
print(f"{A[0] = }")
print(f"{A[4] = }")
print(f"{A[-1] = }")
print(f"{B[2, 1] = }")

# A doesn't have a sixth element
try:
    A[5]
except IndexError as error:
    print(f"IndexError: {error}")

print("\nCreating arrays with np.arange():")
print(f"{np.arange(10) = }")
print(f"{np.arange(2, 3, 0.1) = }")

print("\nSize and shape:")
print(f"{A.size = }, {A.shape = }")
print(f"{B.size = }, {B.shape = }")

print("\nSlicing:")
print(f"{B[2, 0] = }")
print(f"{B[1, :] = }")
