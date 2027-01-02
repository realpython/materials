"""Form a three-dimensional array and inspect its shape."""

import numpy as np

arr = np.arange(36).reshape(3, 4, 3)
print(arr)

# Read the shape from left to right: a 3 by 4 by 3 array
print(arr.shape)
