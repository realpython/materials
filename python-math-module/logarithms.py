import math

print(math.log(4))
print(math.log(3.4))

print(math.log(math.pi, 2))
print(math.log(math.pi, 5))

print(math.log2(math.pi))
print(math.log(math.pi, 2))

print(math.log10(math.pi))
print(math.log(math.pi, 10))

# Half-life of an unknown element from two measurements
initial = 100
remaining = 16.21
years = 100
half_life = (-math.log(2) * years) / math.log(remaining / initial)
print(f"Half-life of the unknown element: {half_life}")
