"""Compare np.linspace() with range(), list comprehensions, and np.arange()."""

import timeit

import numpy as np

# Using range() and list comprehensions
print(list(range(1, 11)))

step = 20 / 24  # Divide the range into 24 intervals
print([-10 + step * interval for interval in range(25)])

# Efficiency comparison between lists and NumPy arrays
numbers_array = np.linspace(-10, 10, 500)
step = 20 / 499
numbers_list = [-10 + step * interval for interval in range(500)]


def test_np():
    return (numbers_array + 2.5) ** 2


def test_list():
    return [(number + 2.5) ** 2 for number in numbers_list]


print(list(test_np()) == test_list())
print(timeit.timeit("test_np()", globals=globals(), number=100000))
print(timeit.timeit("test_list()", globals=globals(), number=100000))

# Using np.arange()
print(list(range(2, 30, 2)))
print(np.arange(2, 30, 2))
print(np.arange(2.34, 31.97, 2))
print(np.arange(1.034, 3.104, 0.34))
print(np.arange(1.034, 3.104, 0.345))
