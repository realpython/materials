def generate_items(iterable):
    for i, item in enumerate(iterable):
        print(f"Checking item: {i}")
        yield item


# Syntax differences
print(all([True, False]))
print(True and False)

# Return values
print(all(["Hello!", 42, {}]))
print("Hello!" and 42 and {})

print(all([1, 2, 3]))
print(1 and 2 and 3)

print(all([0, 1, 2, 3]))
print(0 and 1 and 2 and 3)

print(all([5 > 2, 1 == 1]))
print(5 > 2 and 1 == 1)

# Short-circuit evaluation with all()
# Check both items to get the result
items = generate_items([True, True])
print(all(items))

# Check the first item to get the result
items = generate_items([False, True])
print(all(items))

# Still have a remaining item
print(next(items))

# Short-circuit evaluation with the and operator
# Check both items to get the result
items = generate_items([True, True])
print(next(items) and next(items))

# Check the first item to get the result
items = generate_items([False, True])
print(next(items) and next(items))

# Still have a remaining item
print(next(items))
