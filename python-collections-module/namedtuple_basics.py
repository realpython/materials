from collections import namedtuple

# Use a list of strings as field names
Point = namedtuple("Point", ["x", "y"])
point = Point(2, 4)
print(point)

# Access the coordinates
print(point.x)
print(point.y)
print(point[0])

# Use a generator expression as field names
Point = namedtuple("Point", (field for field in "xy"))
print(Point(2, 4))

# Use a string with comma-separated field names
Point = namedtuple("Point", "x, y")
print(Point(2, 4))

# Use a string with space-separated field names
Point = namedtuple("Point", "x y")
print(Point(2, 4))

# Define default values for fields
Person = namedtuple("Person", "name job", defaults=["Python Developer"])
person = Person("Jane")
print(person)

# Create a dictionary from a named tuple
print(person._asdict())

# Replace the value of a field
person = person._replace(job="Web Developer")
print(person)
