from collections import namedtuple


def custom_divmod(x, y):
    DivMod = namedtuple("DivMod", "quotient remainder")
    return DivMod(*divmod(x, y))


print(divmod(12, 5))

result = custom_divmod(12, 5)
print(result)
print(result.quotient)
print(result.remainder)
