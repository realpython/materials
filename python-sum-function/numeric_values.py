from decimal import Decimal
from fractions import Fraction

# Floating-point numbers
print(sum([10.2, 12.5, 11.8]))
print(sum([10.2, 12.5, 11.8, float("inf")]))
print(sum([10.2, 12.5, 11.8, float("nan")]))

# Complex numbers
print(sum([3 + 2j, 5 + 6j]))

# Decimal numbers
print(repr(sum([Decimal("10.2"), Decimal("12.5"), Decimal("11.8")])))

# Fraction numbers
print(repr(sum([Fraction(51, 5), Fraction(25, 2), Fraction(59, 5)])))
