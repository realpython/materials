def return_none():
    return


r = return_none()
print(r)


def plus_1(num):
    return num + 1


print(plus_1(9))
r = plus_1(9)
print(r)


def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n - 1)


print(factorial(5))


def family():
    yield "Pam"
    yield "Jim"
    yield "Cece"
    yield "Philip"


names = family()
print(names)
print(next(names))
print(next(names))
print(next(names))
print(next(names))
try:
    next(names)
except StopIteration:
    print("StopIteration: the generator is done")
