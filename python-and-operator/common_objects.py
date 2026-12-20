# Using "and" with common objects
print(repr(2 and 3))
print(repr(5 and 0.0))
print(repr([] and 3))
print(repr(0 and {}))
print(repr(False and ""))

# Mixing Boolean expressions and objects
print(repr(2 < 4 and 2))
print(repr(2 and 2 < 4))

print(repr(2 < 4 and []))
print(repr([] and 2 < 4))

print(repr(5 > 10 and {}))
print(repr({} and 5 > 10))

print(repr(5 > 10 and 4))
print(repr(4 and 5 > 10))

# Combining Python logical operators
print(5 or 2 and 2 > 1)
print((5 or 3) and 2 > 1)
