from collections import Counter

print(Counter([1, 1, 2, 3, 3, 3, 4]))

try:
    Counter(([1], [1]))
except TypeError as error:
    print(f"TypeError: {error}")

letters = Counter("mississippi")
print(letters)

# Update the counts of m and i
letters.update(m=3, i=4)
print(letters)

# Add a new key-count pair
letters.update({"a": 2})
print(letters)

# Update with another counter
letters.update(Counter(["s", "s", "p"]))
print(letters)

# Missing items have a count of zero
letters = Counter("mississippi")
print(letters["a"])

# Use Counter as a multiset
multiset = Counter([1, 1, 2, 3, 3, 3, 4, 4])
print(multiset)
print(multiset.keys() == {1, 2, 3, 4})
