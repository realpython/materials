def true_func():
    print("Running true_func()")
    return True


def false_func():
    print("Running false_func()")
    return False


print(true_func() and false_func())  # Case 1
print(false_func() and true_func())  # Case 2
print(false_func() and false_func())  # Case 3
print(true_func() and true_func())  # Case 4

# Use logical and
print(false_func() and true_func())

# Use bitwise and
print(false_func() & true_func())
