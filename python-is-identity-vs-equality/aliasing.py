"""Show how two variables can point to the same list, and how copies differ."""

a = [1, 2, 3]
b = a
a.append(4)
print(f"a = {a}")
print(f"b = {b}")
print(f"a is b: {a is b}")

a = [1, 2, 3]
b = [1, 2, 3]
print(f"Independent lists: a is b -> {a is b}")

a = [1, 2, 3]
b = a.copy()
print(f"Copy: a == b -> {a == b}")
print(f"Copy: a is b -> {a is b}")
