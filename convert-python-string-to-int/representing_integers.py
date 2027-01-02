"""Represent an integer with the str and int data types."""

s = "110"
i = 110
print(repr(s), repr(i))

binary = 0b1010
hexadecimal = "0xa"
print(repr(binary), repr(hexadecimal))

# Python has no prefix for decimal, so these already mean 303:
decimal = 303
hexadecimal_with_prefix = 0x12F
print(repr(decimal), repr(hexadecimal_with_prefix))

# A string can hold any text, prefix or not:
decimal = "303"
hexadecimal_with_prefix = "0x12F"
hexadecimal_no_prefix = "12F"
print(
    repr(decimal),
    repr(hexadecimal_with_prefix),
    repr(hexadecimal_no_prefix),
)
