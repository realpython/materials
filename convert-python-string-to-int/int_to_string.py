"""Convert integers to strings in different number systems."""

print(repr(str(10)))
print(type(str(10)))

# Python evaluates the literal to 210 before str() sees it:
print(repr(str(0b11010010)))

octal = 0o1073
print(repr(f"{octal}"))  # Decimal
print(repr(f"{octal:x}"))  # Hexadecimal
print(repr(f"{octal:b}"))  # Binary

# Add # for the prefix, and use X for uppercase hexadecimal digits:
print(repr(f"{octal:#x}"))
print(repr(f"{octal:#b}"))
print(repr(f"{octal:X}"))

# bin(), oct(), and hex() are shortcuts for the prefixed form:
print(repr(bin(octal)))
print(repr(oct(octal)))
print(repr(hex(octal)))

# Each of them round-trips through int() with base=0:
print(repr(int(hex(octal), base=0)))
