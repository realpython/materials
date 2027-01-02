# Assigning the result of an or expression to a variable
a = 1
b = 2
var1 = a or b
print(var1)

a = None
b = 2
var2 = a or b
print(var2)

a = []
b = {}
var3 = a or b
print(var3)

# Default values for variables
a = 0
b = ""
x = a or b or None
print(x)

default = "default value"
x = a or default
print(x)

# Default return values
lst = []  # Empty list to test max() and min()
try:
    max(lst)
except ValueError as error:
    print(f"ValueError: {error}")
try:
    min(lst)
except ValueError as error:
    print(f"ValueError: {error}")

# Use Python or operator to modify this behavior
print(max(lst or [0]))  # Return 0
print(min(lst or [0]))  # Return 0

# The explicit alternative: the default keyword argument
print(max(lst, default=0))
