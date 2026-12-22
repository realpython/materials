numbers = [10, 5, 6, 4, 7, 8, 20]

# From 0 to 20 (Both included)
print(all(0 <= x <= 20 for x in numbers))

# From 0 to 20 (Both excluded)
print(all(0 < x < 20 for x in numbers))

# From 0 to 20 (integers only)
print(all(x in range(21) for x in numbers))

# All greater than 0
print(all(x > 0 for x in numbers))
