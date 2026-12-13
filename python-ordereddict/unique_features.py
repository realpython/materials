from collections import OrderedDict

# Reorder items with .move_to_end()
numbers = OrderedDict(one=1, two=2, three=3)
numbers.move_to_end("one")
print(numbers)
numbers.move_to_end("one", last=False)
print(numbers)

# Sort an ordered dictionary by key
letters = OrderedDict(b=2, d=4, a=1, c=3)
for key in sorted(letters):
    letters.move_to_end(key)
print(letters)

# Sort an ordered dictionary by value
letters = OrderedDict(a=4, b=3, d=1, c=2)
for key, _ in sorted(letters.items(), key=lambda item: item[1]):
    letters.move_to_end(key)
print(letters)

# Remove items from either end with .popitem()
numbers = OrderedDict(one=1, two=2, three=3)
print(numbers.popitem())
print(numbers.popitem())
print(numbers.popitem())
try:
    numbers.popitem()
except KeyError as error:
    print(f"KeyError: {error}")

numbers = OrderedDict(one=1, two=2, three=3)
print(numbers.popitem(last=False))
print(numbers.popitem(last=False))
print(numbers.popitem(last=False))
try:
    numbers.popitem(last=False)
except KeyError as error:
    print(f"KeyError: {error}")

# Test for equality between dictionaries
letters_0 = OrderedDict(a=1, b=2, c=3, d=4)
letters_1 = OrderedDict(b=2, a=1, c=3, d=4)
letters_2 = OrderedDict(a=1, b=2, c=3, d=4)
print(letters_0 == letters_1)
print(letters_0 == letters_2)

letters_0 = dict(a=1, b=2, c=3, d=4)
letters_1 = dict(b=2, a=1, c=3, d=4)
letters_2 = dict(a=1, b=2, c=3, d=4)
print(letters_0 == letters_1)
print(letters_0 == letters_2)
print(letters_0 == letters_1 == letters_2)

letters_0 = OrderedDict(a=1, b=2, c=3, d=4)
letters_1 = dict(b=2, a=1, c=3, d=4)
print(letters_0 == letters_1)

# Append new attributes to an ordered dictionary
letters = OrderedDict(b=2, d=4, a=1, c=3)
print(letters.__dict__)

letters.sorted_keys = lambda: sorted(letters.keys())
print(vars(letters))
print(letters.sorted_keys())

letters["e"] = 5
print(letters.sorted_keys())

for key in letters.sorted_keys():
    print(key, "->", letters[key])
print(letters)

# A regular dictionary doesn't accept new attributes
letters = dict(b=2, d=4, a=1, c=3)
try:
    letters.sorted_keys = lambda: sorted(letters.keys())
except AttributeError as error:
    print(f"AttributeError: {error}")
