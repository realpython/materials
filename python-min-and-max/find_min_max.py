def find_min(iterable):
    minimum = iterable[0]
    for value in iterable[1:]:
        if value < minimum:
            minimum = value
    return minimum


def find_max(iterable):
    maximum = iterable[0]
    for value in iterable[1:]:
        if value > maximum:
            maximum = value
    return maximum


print(find_min([2, 5, 3, 1, 9, 7]))
print(find_max([2, 5, 3, 1, 9, 7]))
