"""Namespaces, anonymous functions, and reusing SciPy from a namespace."""

import math

import numpy as np
from scipy import integrate

print(math.sqrt(4))
print(repr(np.sqrt(4)))


def say_hello(x):
    print(f"Hello, {x:s}")


say_hello("Eleanor")

print(integrate.quad(lambda x: x**2, 0, 9))
