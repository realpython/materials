def is_divisible(a, b):
    return not a % b


def both_true(a, b):
    return bool(a and b)


print(is_divisible(4, 2))
print(is_divisible(7, 4))

print(both_true(1, 2))
print(both_true(1, 0))
