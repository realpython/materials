from collections import namedtuple
from dataclasses import dataclass
import dis
from struct import Struct
from sys import getsizeof
from types import SimpleNamespace
from typing import NamedTuple

# dict: Simple data objects
car1 = {
    "color": "red",
    "mileage": 3812.4,
    "automatic": True,
}
car2 = {
    "color": "blue",
    "mileage": 40231,
    "automatic": False,
}
print(car2)
print(car2["mileage"])
car2["mileage"] = 12
car2["windshield"] = "broken"
print(car2)

# tuple: Immutable groups of objects
dis.dis(compile("(23, 'a', 'b', 'c')", "", "eval"))
dis.dis(compile("[23, 'a', 'b', 'c']", "", "eval"))

# Fields: color, mileage, automatic
car1 = ("red", 3812.4, True)
car2 = ("blue", 40231.0, False)
print(car1)
print(car2)
print(car2[1])


# Write a custom class: More work, more control
class Car:
    def __init__(self, color, mileage, automatic):
        self.color = color
        self.mileage = mileage
        self.automatic = automatic


car1 = Car("red", 3812.4, True)
car2 = Car("blue", 40231.0, False)
print(car2.mileage)
car2.mileage = 12
car2.windshield = "broken"
# The string representation isn't very useful:
print(car1)


# dataclasses.dataclass: Python 3.7+ data classes
@dataclass
class Car:
    color: str
    mileage: float
    automatic: bool


car1 = Car("red", 3812.4, True)
print(car1)
print(car1.mileage)
car1.mileage = 12
car1.windshield = "broken"
# Type annotations aren't enforced without a type checker like mypy:
print(Car("red", "NOT_A_FLOAT", 99))

# collections.namedtuple: Convenient data objects
p1 = namedtuple("Point", "x y z")(1, 2, 3)
p2 = (1, 2, 3)
print(getsizeof(p1))
print(getsizeof(p2))

Car = namedtuple("Car", "color mileage automatic")
car1 = Car("red", 3812.4, True)
print(car1)
print(car1.mileage)
try:
    car1.mileage = 12
except AttributeError as error:
    print(f"AttributeError: {error}")


# typing.NamedTuple: Improved namedtuples
class Car(NamedTuple):
    color: str
    mileage: float
    automatic: bool


car1 = Car("red", 3812.4, True)
print(car1)
print(car1.mileage)
try:
    car1.windshield = "broken"
except AttributeError as error:
    print(f"AttributeError: {error}")
print(Car("red", "NOT_A_FLOAT", 99))

# struct.Struct: Serialized C structs
MyStruct = Struct("i?f")
data = MyStruct.pack(23, False, 42.0)
# All you get is a blob of data:
print(data)
# Data blobs can be unpacked again:
print(MyStruct.unpack(data))

# types.SimpleNamespace: Fancy attribute access
car1 = SimpleNamespace(color="red", mileage=3812.4, automatic=True)
print(car1)
car1.mileage = 12
car1.windshield = "broken"
del car1.automatic
print(car1)
