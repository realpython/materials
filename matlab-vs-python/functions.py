"""Function definitions, return values, and arguments in Python."""


def addition_documented(num_1, num_2):
    """Adds two numbers together.

    Example
    -------
    >>> total = addition_documented(10, 20)
    >>> total
    30

    """
    return num_1 + num_2


def addition(num_1, num_2):
    return num_1 + num_2


def addition_without_return(num_1, num_2):
    total = num_1 + num_2  # noqa: F841


def add_or_subtract(num_1, num_2, subtract=False):
    """Add or subtract two numbers, depending on the value of subtract."""
    if subtract:
        return num_1 - num_2
    else:
        return num_1 + num_2


var_1 = 20
var_2 = 10
sum_of_vars = addition(var_1, var_2)
print(sum_of_vars)

sum_of_vars = addition_without_return(var_1, var_2)
print(sum_of_vars)

print(add_or_subtract(10, 20))
print(add_or_subtract(10, 20, False))
print(add_or_subtract(10, 20, True))

try:
    add_or_subtract(10)
except TypeError as error:
    print(f"TypeError: {error}")

print(add_or_subtract(num_1=10, num_2=20, subtract=True))
print(add_or_subtract(subtract=True, num_2=20, num_1=10))
print(add_or_subtract(10, 20, subtract=True))

# There are no switch/case blocks in Python
num = 10
if num == 10:
    print("num is 10")
elif num == 20:
    print("num is 20")
else:
    print("num is neither 10 nor 20")
