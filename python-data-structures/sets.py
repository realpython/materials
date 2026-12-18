from collections import Counter

# set: Your go-to set
vowels = {"a", "e", "i", "o", "u"}
squares = {x * x for x in range(10)}
print("e" in vowels)
letters = set("alice")
print(letters.intersection(vowels))
vowels.add("x")
print(vowels)
print(len(vowels))

# frozenset: Immutable sets
vowels = frozenset({"a", "e", "i", "o", "u"})
try:
    vowels.add("p")
except AttributeError as error:
    print(f"AttributeError: {error}")
# Frozensets are hashable and can be used as dictionary keys:
d = {frozenset({1, 2, 3}): "hello"}
print(d[frozenset({1, 2, 3})])

# collections.Counter: Multisets
inventory = Counter()
loot = {"sword": 1, "bread": 3}
inventory.update(loot)
print(inventory)
more_loot = {"sword": 1, "apple": 1}
inventory.update(more_loot)
print(inventory)
print(len(inventory))  # Unique elements
print(sum(inventory.values()))  # Total number of elements
