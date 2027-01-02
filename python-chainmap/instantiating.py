from collections import ChainMap, OrderedDict, defaultdict

# Use no arguments
print(ChainMap())

# Use regular dictionaries
numbers = {"one": 1, "two": 2}
letters = {"a": "A", "b": "B"}

print(ChainMap(numbers, letters))
print(ChainMap(numbers, {"a": "A", "b": "B"}))

# Use other mappings
numbers = OrderedDict(one=1, two=2)
letters = defaultdict(str, {"a": "A", "b": "B"})
print(ChainMap(numbers, letters))

# Build a chain map from an iterable of keys
print(ChainMap.fromkeys(["one", "two", "three"]))
print(ChainMap.fromkeys(["one", "two", "three"], 0))
