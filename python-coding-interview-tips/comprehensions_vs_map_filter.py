numbers = [4, 2, 1, 6, 9, 7]


def square(x):
    return x * x


def is_odd(x):
    return bool(x % 2)


print(list(map(square, numbers)))
print([square(x) for x in numbers])

print(list(filter(is_odd, numbers)))
print([x for x in numbers if is_odd(x)])
