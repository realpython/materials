# Sorting in reverse order
numbers = [10, 3, 7]
print(sorted(numbers))
print(sorted(numbers, reverse=True))

# Sorting strings by length
words = ["banana", "pie", "Washington", "book"]
print(sorted(words, key=len))

# Ignoring the case
print(sorted(["ape", "Zebra", "elephant"]))
print(sorted(["ape", "Zebra", "elephant"], key=str.lower))


# The key function must take exactly one argument
def add(x, y):
    return x + y


try:
    sorted([1, 2, 3], key=add)
except TypeError as error:
    print("TypeError:", error)

# The key function must handle every value
values_to_cast = ["11", "3", "2"]
print(sorted(values_to_cast, key=int))

values_to_cast = ["11", "3", "2", "A"]
try:
    sorted(values_to_cast, key=int)
except ValueError as error:
    print("ValueError:", error)


# Using your own functions and lambda functions as keys
def reverse_word(word):
    return word[::-1]


words = ["cookie", "banana", "donut", "pizza"]
print(sorted(words, key=reverse_word))
print(sorted(words, key=lambda word: word[::-1]))

# Sorting by multiple criteria with tuples
words = ["banana", "pie", "Washington", "book", "rook"]
print(sorted(words, key=lambda word: (len(word), word)))
print(sorted(words, key=len, reverse=True))
