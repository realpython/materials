import cmath
import math

# The exponent operator and pow()
print(f"{25**0.5 = }")
print(f"{pow(25, 0.5) = }")

# Negative numbers and operator precedence
print(f"{(-25) ** 0.5 = }")
print(f"{-(25**0.5) = }")

# Complex square roots with cmath
print(f"{cmath.sqrt(-25) = }")

# Integer square roots with math.isqrt()
print(f"{math.isqrt(25) = }")
print(f"{math.isqrt(26) = }")
print(f"{math.isqrt(10**40) = }")
print(f"{math.sqrt(10**40) = }")
