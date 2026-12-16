"""An overview of basic array operations in NumPy."""

import numpy as np

# Basic mathematical operators work element-wise
arr_1 = np.array([1, 2, 3])
arr_2 = np.array([4, 5, 6])
print(repr(arr_1 * arr_2))
print(repr(arr_1 @ arr_2))
print(repr(np.dot(arr_1, arr_2)))

# One-dimensional arrays are vectors
arr_vec = np.array([1, 2, 3])
print(arr_vec.shape)

arr_row = np.array([[1, 2, 3]])
print(arr_row.shape)

arr_col = np.array([[1], [2], [3]])
print(arr_col.shape)

arr_vec_transp = np.transpose(arr_vec)
print(arr_vec_transp.shape)

try:
    arr_row @ arr_row
except ValueError as error:
    print(f"ValueError: {error}")

try:
    np.dot(arr_row, arr_row)
except ValueError as error:
    print(f"ValueError: {error}")

print(repr(arr_row.T))
sc_prod = arr_row @ arr_row.T
print(repr(sc_prod))
print(sc_prod.shape)
print(repr(sc_prod[0, 0]))

arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(arr_2d.shape)

# Creating arrays is very flexible
arr_1 = np.arange(1, 7)
print(repr(arr_1))
print(arr_1.shape)

arr_2 = np.arange(1, 7, 2)
print(repr(arr_2))

arr_3 = np.arange(2, 7, 2)
print(repr(arr_3))

# The colon operator is very powerful
arr_1 = np.arange(1, 7, 2)
print(repr(arr_1[1:]))

arr_2 = np.arange(1, 7)
print(repr(arr_2[1:4]))
print(repr(arr_2[1::2]))
print(repr(arr_2[:2:-1]))
print(repr(arr_2[:]))

# Array slices are views of arrays
arr_1 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
arr_2 = arr_1[1:, 1:]
print(repr(arr_2))

arr_2[0, 0] = 10
print(repr(arr_2))
print(repr(arr_1))

arr_1[-1, -1] = 42
print(repr(arr_1))
print(repr(arr_2))

arr_3 = np.copy(arr_2)
arr_3[1, 0] = 37
print(repr(arr_3))
print(repr(arr_2))
