import math

print(math.isclose(6, 7))
print(math.isclose(6.999999999, 7))
print(math.isclose(6, 7, rel_tol=0.2))

print(math.isclose(6, 7, abs_tol=1.0))
print(math.isclose(6, 7, abs_tol=0.2))

print(math.isclose(1, 1.0000001, abs_tol=1e-08))
print(math.isclose(1, 1.00000001, abs_tol=1e-08))

print(math.isclose(math.nan, 1e308))
print(math.isclose(math.nan, math.nan))
print(math.isclose(math.inf, 1e308))
print(math.isclose(math.inf, math.inf))
