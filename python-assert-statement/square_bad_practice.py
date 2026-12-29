# Bad practice
def square(x):
    assert x >= 0, "only positive numbers are allowed"
    return x**2


try:
    square(-2)
except AssertionError as error:
    print(error)
