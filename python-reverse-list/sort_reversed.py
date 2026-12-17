# Sort a list in place in reverse order
digits = [0, 5, 7, 3, 4, 9, 1, 6, 3, 8]
digits.sort(reverse=True)
print(digits)

# Create a new list sorted in reverse order
digits = [0, 5, 7, 3, 4, 9, 1, 6, 3, 8]
print(sorted(digits, reverse=True))

for digit in sorted(digits, reverse=True):
    print(digit)
