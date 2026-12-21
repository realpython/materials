import math

# Greatest common divisor and least common multiple
print(math.gcd(15, 25))
print(math.gcd(12, 18, 30))
print(math.gcd(-15, 25))
print(math.lcm(4, 6))
print(math.lcm(4, 6, 10))

# Accurate floating-point sums
values = [1, 1e100, 1, -1e100] * 10000
print(sum(values))
print(math.fsum(values))

# Square roots
print(math.sqrt(25))
print(math.sqrt(2))

# Angle conversions
print(math.radians(180))
print(math.degrees(math.pi / 2))

# Trigonometry
print(math.sin(math.radians(90)))
print(math.cos(0))
print(math.tan(math.pi / 4))
print(math.degrees(math.atan(1)))
print(math.hypot(3, 4))
