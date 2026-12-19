from itertools import chain
from math import fsum

# Summing floating-point numbers with math.fsum()
print(sum([1, 1e100, 1, -1e100]))
print(fsum([1, 1e100, 1, -1e100]))

print(sum([0.1, 0.2]))
print(fsum([0.1, 0.2]))
print(f"{0.1:.28f}")
print(f"{0.2:.28f}")

print(sum([1e-16, 1, 1e16]))
print(fsum([1e-16, 1, 1e16]))
print(sum([1, 1, 1e100, -1e100] * 10_000))
print(fsum([1, 1, 1e100, -1e100] * 10_000))

# Concatenating iterables with itertools.chain()
numbers = chain([1, 2, 3], [4, 5, 6], [7, 8, 9])
print(next(numbers))
print(next(numbers))
print(list(chain([1, 2, 3], [4, 5, 6], [7, 8, 9])))

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(list(chain(*matrix)))

# Concatenating strings with str.join()
greeting = ["Hello,", "welcome to", "Real Python!"]
print(" ".join(greeting))
