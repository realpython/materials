letters = ["A", "B", "C", "X", "Y", "Z"]

# List comprehensions
print(repr(min(letters)))
print(repr(min([letter.lower() for letter in letters])))

print(repr(max(letters)))
print(repr(max([letter.lower() for letter in letters])))

# The key argument instead of a comprehension
print(repr(min(letters, key=str.lower)))

# Generator expressions
print(repr(min(letter.lower() for letter in letters)))
print(repr(max(letter.lower() for letter in letters)))
