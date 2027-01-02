# Calling min() and max() with a single iterable argument
print(min([3, 5, 9, 1, -5]))
print(max([3, 5, 9, 1, -5]))

try:
    min([])
except ValueError as error:
    print(f"ValueError: {error}")

try:
    max([])
except ValueError as error:
    print(f"ValueError: {error}")

# Mixing integers and floating-point numbers
print(min([3, 5.0, 9, 1.0, -5]))
print(max([3, 5.0, 9, 1.0, -5]))

# Mixing numbers and strings doesn't work
try:
    min([3, "5.0", 9, 1.0, "-5"])
except TypeError as error:
    print(f"TypeError: {error}")

try:
    max([3, "5.0", 9, 1.0, "-5"])
except TypeError as error:
    print(f"TypeError: {error}")

# Calling min() and max() with multiple arguments
print(min(3, 5, 9, 1, -5))
print(max(3, 5, 9, 1, -5))
