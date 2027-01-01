# A long compound condition
x = 42

if isinstance(x, int) and 0 <= x <= 100 and x % 2 == 0:
    print("Valid input")
else:
    print("Invalid input")

# The same check with all()
validation_conditions = (
    isinstance(x, int),
    0 <= x <= 100,
    x % 2 == 0,
)

if all(validation_conditions):
    print("Valid input")
else:
    print("Invalid input")


# Reusable validation functions
def is_integer(x):
    return isinstance(x, int)


def is_between(a=0, b=100):
    return lambda x: a <= x <= b


def is_even(x):
    return x % 2 == 0


validation_conditions = (
    is_integer,
    is_between(0, 100),
    is_even,
)

for x in (4.2, -42, 142, 43, 42):
    print(f"Is {x} valid?", end=" ")
    print(all(condition(x) for condition in validation_conditions))
