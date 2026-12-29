from functools import reduce


# Using a for loop
def check_any_true(iterable):
    for item in iterable:
        if item:
            return True
    return False


print(check_any_true([0, 0, 0, 1, 0]))
print(check_any_true([0, 0, 0, 0, 0]))
print(check_any_true([]))


# Using a user-defined function
def any_true(a, b):
    return bool(a or b)


print(any_true(1, 0))
print(any_true(0, 1))
print(any_true(0, 0))

# The or operator returns one of its operands
a = 1
b = 2
print(a or b)

a = 0
b = 1
print(a or b)

a = 0
b = []
print(a or b)

print(reduce(any_true, [0, 0, 0, 1, 0]))
print(reduce(any_true, [0, 0, 0, 0, 0]))
print(reduce(any_true, [], False))

# Using a lambda function
print(reduce(lambda a, b: bool(a or b), [0, 0, 1, 1, 0]))
print(reduce(lambda a, b: bool(a or b), [0, 0, 0, 0, 0]))
print(reduce(lambda a, b: bool(a or b), [], False))

# Using any()
print(any([0, 0, 0, 0, 0]))
print(any([0, 0, 0, 1, 0]))
print(any([]))
