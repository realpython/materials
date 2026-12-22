bool_exps = [
    5 > 2,
    1 == 1,
    42 < 50,
]
print(all(bool_exps))

objects = ["Hello!", 42, {}]
print(all(objects))

general_exps = [
    5**2,
    42 - 3,
    int("42"),
]
print(all(general_exps))

empty = []
print(all(empty))

# Confirm the table of truth
print(all([True, True, True]))
print(all([False, False, False]))
print(all([False, True, True]))
print(all([]))


# Short-circuit evaluation with side effects
def is_true(value):
    print("Side effect!")
    return bool(value)


values = [0, 1]

conditions = (is_true(n) for n in values)
print(all(conditions))

conditions = (is_true(n) for n in reversed(values))
print(all(conditions))
