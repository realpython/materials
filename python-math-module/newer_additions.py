"""Functions added to the math module in Python 3.8 through 3.15.

This script requires Python 3.15 or later.
"""

import math
import math.integer

# Python 3.8: combinations and permutations
print(math.comb(52, 5))
print(math.perm(52, 5))

# Python 3.8: exact integer square root
print(math.isqrt(17))
print(math.isqrt(10**40 + 1))
print(math.sqrt(10**40 + 1))

# Python 3.15: the math.integer module
print(math.integer.factorial(7))
print(math.integer.gcd(12, 18, 30))
print(math.integer.factorial is math.factorial)

# Python 3.8: products, distances, and N-dimensional hypot()
print(math.prod([1, 2, 3, 4]))
print(math.dist((1, 2), (4, 6)))
print(math.hypot(1, 2, 2))

# Python 3.12: dot product in one step
print(math.sumprod([1, 2, 3], [4, 5, 6]))

# Python 3.11: cube roots and powers of two
print(math.cbrt(-8))
print(math.exp2(10))

# Python 3.15: NaN-aware maximum and minimum
print(math.fmax(math.nan, 7))
print(max(math.nan, 7))
