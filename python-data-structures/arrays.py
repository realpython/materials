import array

# list: Mutable dynamic arrays
arr = ["one", "two", "three"]
print(arr[0])
print(arr)
arr[1] = "hello"
print(arr)
del arr[1]
print(arr)
# Lists can hold arbitrary data types:
arr.append(23)
print(arr)

# tuple: Immutable containers
arr = ("one", "two", "three")
print(arr[0])
print(arr)
try:
    arr[1] = "hello"
except TypeError as error:
    print(f"TypeError: {error}")
# Adding elements creates a copy of the tuple:
print(arr + (23,))

# array.array: Basic typed arrays
arr = array.array("f", (1.0, 1.5, 2.0, 2.5))
print(arr[1])
print(arr)
arr[1] = 23.0
print(arr)
del arr[1]
print(arr)
arr.append(42.0)
print(arr)
# Arrays are "typed":
try:
    arr[1] = "hello"
except TypeError as error:
    print(f"TypeError: {error}")

# str: Immutable arrays of Unicode characters
arr = "abcd"
print(repr(arr[1]))
print(repr(arr))
try:
    arr[1] = "e"
except TypeError as error:
    print(f"TypeError: {error}")
# Strings can be unpacked into a list to get a mutable representation:
print(list("abcd"))
print(repr("".join(list("abcd"))))
# Strings are recursive data structures:
print(type("abc"))
print(type("abc"[0]))

# bytes: Immutable arrays of single bytes
arr = bytes((0, 1, 2, 3))
print(arr[1])
# Bytes literals have their own syntax:
print(arr)
arr = b"\x00\x01\x02\x03"
# Only valid bytes are allowed:
try:
    bytes((0, 300))
except ValueError as error:
    print(f"ValueError: {error}")
try:
    arr[1] = 23
except TypeError as error:
    print(f"TypeError: {error}")

# bytearray: Mutable arrays of single bytes
arr = bytearray((0, 1, 2, 3))
print(arr[1])
print(arr)
arr[1] = 23
print(arr)
print(arr[1])
# Bytearrays can grow and shrink in size:
del arr[1]
print(arr)
arr.append(42)
print(arr)
# Bytearrays can only hold bytes (integers in the range 0 <= x <= 255):
try:
    arr[1] = 300
except ValueError as error:
    print(f"ValueError: {error}")
# Bytearrays can be converted back into bytes objects (this copies the data):
print(bytes(arr))
