from collections import deque

# Use different iterables to create deques
print(deque((1, 2, 3, 4)))
print(deque([1, 2, 3, 4]))
print(deque("abcd"))

# Unlike lists, deque doesn't support .pop() with arbitrary indices
try:
    deque("abcd").pop(2)
except TypeError as error:
    print(f"TypeError: {error}")

# Extend an existing deque
numbers = deque([1, 2])
numbers.extend([3, 4, 5])
print(numbers)

numbers.extendleft([-1, -2, -3, -4, -5])
print(numbers)

# Insert an item at a given position
numbers.insert(5, 0)
print(numbers)

# Rotate the items
ordinals = deque(["first", "second", "third"])
ordinals.rotate()
print(ordinals)

ordinals.rotate(2)
print(ordinals)

ordinals.rotate(-2)
print(ordinals)

ordinals.rotate(-1)
print(ordinals)

# Deques support indexing but not slicing
print(ordinals[1])

try:
    ordinals[0:2]
except TypeError as error:
    print(f"TypeError: {error}")
