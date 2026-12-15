def my_any(iterable):
    for item in iterable:
        if item:
            # Short-circuit
            return True
    return False


def no_dead_code(condition):
    if condition:
        return 42
    print("Hello, World")


print(my_any([0, 0, 1, 0, 0]))
print(my_any([0, 0, 0, 0, 0]))

print(no_dead_code(True))
no_dead_code(False)
