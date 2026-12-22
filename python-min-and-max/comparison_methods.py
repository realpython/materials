from person import Person

# Built-in types implement .__lt__() and .__gt__()
for data_type in (int, float, str, list, tuple, dict):
    print(
        data_type.__name__,
        "__lt__" in dir(data_type) and "__gt__" in dir(data_type),
    )

# Custom classes that implement .__lt__() and .__gt__()
jane = Person("Jane Doe", "2004-08-15")
john = Person("John Doe", "2001-02-07")

print(jane < john)
print(jane > john)

print(min(jane, john))
print(max(jane, john))


# Custom classes that don't implement .__lt__() and .__gt__()
class Number:
    def __init__(self, value):
        self.value = value


x = Number(21)
y = Number(42)

try:
    min(x, y)
except TypeError as error:
    print(f"TypeError: {error}")

try:
    max(x, y)
except TypeError as error:
    print(f"TypeError: {error}")
