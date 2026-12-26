import math

# Baseline and sideline of a regulation tennis court, in feet
a = 27
b = 39

# The hypotenuse of the right triangle, in feet
distance = math.sqrt(a**2 + b**2)
print(f"{distance = }")
print(f"{distance / 3.281 = :.1f} meters")

# math.hypot() does the same calculation in one call
print(f"{math.hypot(a, b) = }")
