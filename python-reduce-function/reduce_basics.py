import sys
from functools import reduce


def my_add(a, b):
    result = a + b
    print(f"{a} + {b} = {result}")
    return result


print(my_add(5, 5))

numbers = [0, 1, 2, 3, 4]

print(reduce(my_add, numbers))

# Using an initial value
print(reduce(my_add, numbers, 100))

# Passing initial as a keyword argument (Python 3.14+)
if sys.version_info >= (3, 14):
    print(reduce(my_add, numbers, initial=100))

# Using an initial value with an empty iterable
print(reduce(my_add, [], 0))

# Using no initial value with an empty iterable
try:
    reduce(my_add, [])
except TypeError as error:
    print(f"TypeError: {error}")
