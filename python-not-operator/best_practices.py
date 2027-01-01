# Test for membership
numbers = [1, 2, 3, 4]
print(3 in numbers)
print(5 in numbers)

# Bad practice
print(not "c" in ["a", "b", "c"])  # noqa: E713
# Best practice
print("c" not in ["a", "b", "c"])

x = 30
# Between 20 and 40
print(x in range(20, 41))
# Outside 20 and 40
print(x not in range(20, 41))

# Check the identity of objects
obj = None
print(obj is None)

# Bad practice
print(not obj is None)  # noqa: E714
# Best practice
print(obj is not None)


# Avoid unnecessary negative logic
def custom_abs_negative(number):
    if not number < 0:
        return number
    return -number


def custom_abs(number):
    if number < 0:
        return -number
    return number


print(custom_abs_negative(42))
print(custom_abs_negative(-42))
print(custom_abs(42))
print(custom_abs(-42))

x = 27

# Use negative logic
if not x == 42:
    print("not 42")

# Use positive logic
if x != 42:
    print("not 42")
