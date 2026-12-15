"""There is one string type in Python, but NumPy has several string dtypes."""

import numpy as np

arr = np.array(("Real", "Python"))
print(repr(arr))

arr[0] = "My favorite language is Python"
print(repr(arr))

arr_2 = np.array(("Real", "Python"), dtype=object)
print(repr(arr_2))

arr_2[0] = "My favorite language is Python"
print(repr(arr_2))

print(arr.shape)
print(arr_2.shape)
