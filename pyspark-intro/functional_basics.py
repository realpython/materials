from functools import reduce

x = ["Python", "programming", "is", "awesome!"]

print(sorted(x))
print(sorted(x, key=lambda arg: arg.lower()))

print(list(filter(lambda arg: len(arg) < 8, x)))


def is_less_than_8_characters(item):
    return len(item) < 8


results = []
for item in x:
    if is_less_than_8_characters(item):
        results.append(item)
print(results)

print(list(map(lambda arg: arg.upper(), x)))

results = []
for item in x:
    results.append(item.upper())
print(results)

print(reduce(lambda val1, val2: val1 + val2, x))
