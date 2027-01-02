"""List comprehensions compared with a loop written the C++ way."""

print([x**2 for x in range(5)])

odd_squares = [x**2 for x in range(5) if x % 2]
print(odd_squares)

# The same result, written the way many C++ developers start out
# fmt: off
odd_squares = []
for ii in range(5):
    if (ii % 2):
        odd_squares.append(ii * ii)
# fmt: on
print(odd_squares)
