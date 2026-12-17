# Reverse a list in place with .reverse()
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
digits.reverse()
print(digits)

# .reverse() returns None
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
reversed_digits = digits.reverse()
print(reversed_digits is None)

# Swap items by index using a loop
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
for i in range(len(digits) // 2):
    digits[i], digits[-1 - i] = digits[-1 - i], digits[i]
print(digits)

# Pop the last item and insert it at the current index
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
for i in range(len(digits)):
    last_item = digits.pop()
    digits.insert(i, last_item)
print(digits)
