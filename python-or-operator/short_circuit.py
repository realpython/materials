print(True or 4 < 3)


def true_func():
    print("Running true_func()")
    return True


def false_func():
    print("Running false_func()")
    return False


print(true_func() or false_func())  # Case 1
print(false_func() or true_func())  # Case 2
print(false_func() or false_func())  # Case 3
print(true_func() or true_func())  # Case 4
