import numpy as np

numbers = np.array([4, 7, 9, 23, 10, 6])
print(type(numbers))
print(len(numbers))

numbers = [
    [11, 1, 10, 10, 15],
    [14, 9, 16, 4, 4],
    [28, 1, 19, 7, 7],
]

numbers_array = np.array(numbers)
print(repr(numbers_array))
print(len(numbers_array))
print(numbers_array.shape)
print(len(numbers_array.shape))
print(numbers_array.ndim)

array_3d = np.random.randint(1, 20, [2, 3, 4])
print(repr(array_3d))
print(array_3d.shape)
print(len(array_3d))
