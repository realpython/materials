# Non-comparable data types
mixed_types = [None, 0]
try:
    sorted(mixed_types)
except TypeError as error:
    print("TypeError:", error)

try:
    None < 0
except TypeError as error:
    print("TypeError:", error)

# Integers and Booleans can be compared
print(sorted([1, False, True, 0]))
print(0 == False)
print(1 == True)

# Sorting similar strings
print(sorted(["aaa", "a"]))
print(sorted(["aaa", "ab", "a"]))
print(ord("b"))
print(ord("a"))
