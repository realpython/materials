import math

# Squares and perfect squares
n = 5
x = n**2
print(f"{x = }")
print(f"{1**2 = }, {2**2 = }, {3**2 = }")

# The square root of a positive number
print(f"{math.sqrt(49) = }")
print(f"{math.sqrt(70.5) = }")
print(f"{8.396427811873332**2 = }")
print(f"{math.sqrt(2) ** 2 = }")

# The square root of zero
print(f"{math.sqrt(0) = }")

# The square root of a negative number
try:
    math.sqrt(-25)
except ValueError as error:
    print(f"ValueError: {error}")
