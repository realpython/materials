from array import array
from collections import deque

# Array of integer numbers
int_array = array("i", [1, 2, 3])
print(int_array)
print(int_array[0])
print(int_array[:2])
int_array[2] = 4
print(int_array)

# Adding a floating-point number to an integer array fails
a = array("i", [1, 2, 3])
try:
    a.append(1.5)
except TypeError as error:
    print(f"TypeError: {error}")

# Adding an integer number to a floating-point array works
float_array = array("f", [1.0, 2.0, 3.0])
float_array.append(4)
print(float_array)

# Deques support .append() and .appendleft()
d = deque([1, "a", 3.0])
d.append("b")
print(d)

d = deque([1, "a", 3.0])
d.appendleft(-1.0)
print(d)
print(d.pop())
print(d.popleft())
print(d)
