# Create a reversed copy with reversed()
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
reversed_digits = reversed(digits)
print(reversed_digits)
print(list(reversed_digits))

# The iterator sees changes to the underlying list
fruits = ["apple", "banana", "orange"]
reversed_fruit = reversed(fruits)  # Get the iterator
fruits[-1] = "kiwi"  # Modify the last item
print(repr(next(reversed_fruit)))  # The iterator sees the change

fruits = ["apple", "banana", "orange"]
print(list(reversed(fruits)))

# reversed() works with any sequence
print(list(reversed(range(10))))
print(list(reversed("Python")))

# reversed() doesn't work with iterators or unordered iterables
for iterable in (iter([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]), {0, 1, 2, 3, 4}):
    try:
        reversed(iterable)
    except TypeError as error:
        print(f"TypeError: {error}")

# Reverse with slicing
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(digits[1:5])
print(digits[0::2])
print(digits[::3])
print(digits[len(digits) - 1 :: -1])  # Set step to -1
print(digits[::-1])  # Rely on default index values
print(digits)

# Reverse with slice()
print(slice(0, len(digits)))
print(digits[slice(0, len(digits))])
print(slice(len(digits) - 1, None, -1))
print(digits[slice(len(digits) - 1, None, -1)])
print(digits[slice(None, None, -1)])
