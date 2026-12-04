# The not Boolean operator
print(not True)
print(not False)


def print_and_true():
    print("I got called")
    return True


print(not print_and_true())


# The and Boolean operator
def print_and_return(x):
    print(f"I am returning {x}")
    return x


print(True and print_and_return(True))
print(True and print_and_return(False))
print(False and print_and_return(True))
print(False and print_and_return(False))


def inverse_and_true(n):
    1 // n
    return True


print(inverse_and_true(5))
try:
    inverse_and_true(0)
except ZeroDivisionError as error:
    print(f"ZeroDivisionError: {error}")
print(False and inverse_and_true(0))

# The or Boolean operator
print(True or print_and_true())
print(False or print_and_true())
