def empty_function():
    pass


class EmptyClass:
    pass


if True:
    pass

with open("names.txt") as input_file:
    for name in input_file:
        print(name.strip())

p10 = lambda x: x**10  # noqa: E731
print(p10(2))


def p10_with_def(x):
    return x**10


print(p10_with_def(2))

ids = ["id1", "id2", "id30", "id3", "id20", "id10"]
print(sorted(ids))
print(sorted(ids, key=lambda x: int(x[2:])))


def sort_by_int(x):
    return int(x[2:])


print(sorted(ids, key=sort_by_int))
