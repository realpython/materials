from collections import OrderedDict

# Create an empty ordered dictionary and add items
numbers = OrderedDict()
numbers["one"] = 1
numbers["two"] = 2
numbers["three"] = 3
print(numbers)

# Create ordered dictionaries from iterables, dictionaries, and keywords
print(OrderedDict([("one", 1), ("two", 2), ("three", 3)]))
print(OrderedDict({("a", 1), ("b", 2), ("c", 3)}))
print(OrderedDict({"one": 1, "two": 2, "three": 3}))
print(OrderedDict(one=1, two=2, three=3))

keys = ["one", "two", "three"]
print(OrderedDict.fromkeys(keys, 0))

# Insert, delete, and update items
numbers = OrderedDict(one=1, two=2, three=3)
numbers["four"] = 4
print(numbers)

numbers = OrderedDict(one=1, two=2, three=3)
del numbers["one"]
print(numbers)
numbers["one"] = 1
print(numbers)

numbers = OrderedDict(one=1, two=2, three=3)
numbers["one"] = 1.0
print(numbers)
numbers.update(two=2.0)
print(numbers)

# Iterate over an ordered dictionary
numbers = OrderedDict(one=1, two=2, three=3)

for key in numbers:
    print(key, "->", numbers[key])

for key, value in numbers.items():
    print(key, "->", value)

for key in numbers.keys():
    print(key, "->", numbers[key])

for value in numbers.values():
    print(value)

# Iterate in reverse order
for key in reversed(numbers):
    print(key, "->", numbers[key])

for key, value in reversed(numbers.items()):
    print(key, "->", value)

for key in reversed(numbers.keys()):
    print(key, "->", numbers[key])

for value in reversed(numbers.values()):
    print(value)
