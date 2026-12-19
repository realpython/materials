# The required argument: iterable
print(sum([1, 2, 3, 4, 5]))  # A list
print(sum((1, 2, 3, 4, 5)))  # A tuple
print(sum({1, 2, 3, 4, 5}))  # A set
print(sum(range(1, 6)))  # A range
print(sum({1: "one", 2: "two", 3: "three"}))  # A dictionary
print(sum({1: "one", 2: "two", 3: "three"}.keys()))

# A list comprehension and a generator expression
print(sum([x**2 for x in range(1, 6)]))
print(sum(x**2 for x in range(1, 6)))

# The optional argument: start
print(sum([1, 2, 3, 4, 5], 100))  # Positional argument
print(sum([1, 2, 3, 4, 5], start=100))  # Keyword argument
