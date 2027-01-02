digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Iterate with reversed()
for digit in reversed(digits):
    print(digit)

# Iterate with the [::-1] slicing operator
for digit in digits[::-1]:
    print(digit)

# Square values in reverse order
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
for i, number in enumerate(numbers[::-1]):
    numbers[i] = number**2
print(numbers)
