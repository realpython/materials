"""Use the dtype, endpoint, retstep, and axis parameters of np.linspace()."""

import numpy as np

# The dtype parameter
numbers = np.linspace(-10, 10, 20)
print(numbers, numbers.dtype)

numbers = np.linspace(-10, 10, 11)
print(numbers, numbers.dtype)

numbers = np.linspace(-10, 10, 11, dtype=int)
print(numbers, numbers.dtype)
print(type(numbers[0]))

numbers = np.linspace(-10, 10, 11, dtype=np.int64)
print(numbers)

# Integer values are rounded down toward negative infinity
print(np.linspace(-5, 5, 20, dtype=np.int64))

# The endpoint and retstep parameters
print(np.linspace(-5, 5, 20, endpoint=False))

numbers, step = np.linspace(-5, 5, 20, retstep=True)
print(numbers)
print(repr(step))

# Nonscalar start and stop values create higher-dimensional arrays
output = np.linspace(start=[2, 5, 9], stop=[100, 130, 160], num=10)
print(output)
print(output.shape)
print(output[0])
print(repr(output[0][2]))

# The axis parameter returns the transposed version
output = np.linspace(
    start=[2, 5, 9],
    stop=[100, 130, 160],
    num=10,
    axis=1,
)
print(output)
print(output.shape)
