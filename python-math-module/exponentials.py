import math
import timeit

print(math.exp(21))
print(math.exp(-1.2))

print(timeit.timeit("math.e ** 308", setup="import math"))
print(timeit.timeit("pow(math.e, 308)", setup="import math"))
print(timeit.timeit("math.exp(308)", setup="import math"))

# Radioactive decay of strontium-90 (half-life 38.1 years)
half_life = 38.1
initial = 100
years = 100
remaining = initial * math.exp(-math.log(2) * years / half_life)
print(f"Remaining quantity of Sr-90: {remaining}")
