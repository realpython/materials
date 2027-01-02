from functools import reduce


# Using a for loop
def check_all_true(iterable):
    for item in iterable:
        if not item:
            return False
    return True


print(check_all_true([1, 1, 1, 1, 1]))
print(check_all_true([1, 1, 1, 1, 0]))
print(check_all_true([]))


# Using a user-defined function
def both_true(a, b):
    return bool(a and b)


print(both_true(1, 1))
print(both_true(1, 0))
print(both_true(0, 0))

# The and operator returns one of its operands
a = 0
b = 1
print(a and b)
print(bool(a and b))

a = 1
b = 2
print(a and b)
print(bool(a and b))

print(reduce(both_true, [1, 1, 1, 1, 1]))
print(reduce(both_true, [1, 1, 1, 1, 0]))
print(reduce(both_true, [], True))

# Using a lambda function
print(reduce(lambda a, b: bool(a and b), [0, 0, 1, 0, 0]))
print(reduce(lambda a, b: bool(a and b), [1, 1, 1, 2, 1]))
print(reduce(lambda a, b: bool(a and b), [], True))

# Using all()
print(all([1, 1, 1, 1, 1]))
print(all([1, 1, 1, 0, 1]))
print(all([]))
