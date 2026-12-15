"""Syntax differences between MATLAB and Python: the examples you'll see."""

# Whitespace at the beginning of a line is significant
num = 10

if num == 10:
    print("num is equal to 10")
else:
    print("num is not equal to 10")

print("I am now outside the if block")

# Conditional statements use elif
num = 10
if num == 10:
    print("num is equal to 10")
elif num == 20:
    print("num is equal to 20")
else:
    print("num is neither 10 nor 20")

# Calling functions and indexing sequences use different brackets
arr = [10, 20, 30]
print(arr[0])
print(sum(arr))

# The first index in a sequence is 0
print(arr[0])
print(arr[1])
a_string = "a string"
print(repr(a_string[0]))
print(repr(a_string[1]))

# The last element of a sequence has index -1
print(arr[-1])
print(arr[-2])
print(arr[-3])

# Exponentiation is done with **
print(10**2)

# The length of a sequence is found with len()
print(len([10, 20, 30]))
print(len("a string"))

# Console output is shown with print()
val_1 = 10
val_2 = 20
str_1 = "any number of arguments"
print(val_1, val_2, str_1)
print(val_1, val_2, str_1, sep="; ")
print(val_1, val_2, str_1, sep="; ", end=";\n")
print(f"The value of val_1 = {val_1:8.3f}")
print(f"The value of {val_1=} and {val_2=}")
