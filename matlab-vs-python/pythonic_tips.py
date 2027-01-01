"""Tips and tricks to make your code Pythonic."""

import math

# Lists
lst_1 = [1, "b", 3.0]
for item in lst_1:
    print(item)

for index, item in enumerate(lst_1):
    print(f"The index is {index} and the item is {item}")

# Dictionaries
cities = {
    "Cleveland": 383_793,
    "Pittsburgh": 301_048,
    "Hartford": 122_587,
}
print(cities["Cleveland"])

cities["Providence"] = 180_393

try:
    cities["New York City"]
except KeyError as error:
    print(f"KeyError: {error}")


# How to handle exceptions
def my_sqrt(number):
    print(f"You passed the argument: {number!r}")
    try:
        return math.sqrt(number)
    except ValueError:
        print("You passed a number that cannot be operated on")
    except TypeError:
        print("You passed an argument that was not a number")


print(my_sqrt(4.0))
print(my_sqrt(-1.0))
print(my_sqrt("4.0"))
