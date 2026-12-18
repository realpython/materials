"""Convert strings to integers with int()."""

print(repr(int("10")))
print(type(int("10")))

# Whitespace, a sign, and underscores between digits are all fine:
print(repr(int(" 42 ")))
print(repr(int("-42")))
print(repr(int("1_000_000")))

# Without a base, int() reads a binary-looking string as decimal:
binary = "11010010"
print(repr(int(binary)))

# Tell int() which number system the string uses:
print(repr(int("0x12F", base=16)))
print(repr(int("12F", base=16)))
print(repr(int("0b11010010", base=2)))

# With base=0, int() reads the prefix from the string itself:
print(repr(int("0x12F", base=0)))
print(repr(int("0b11010010", base=0)))
print(repr(int("303", base=0)))

# Any base from 2 to 36 works:
print(repr(int("10", base=3)))
