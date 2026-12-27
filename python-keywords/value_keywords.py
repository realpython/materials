x = True
print(x is True)

y = False
print(y is False)

x = "this is a truthy value"
print(x is True)
print(bool(x) is True)

y = ""  # This is falsy
print(y is False)
print(bool(y) is False)

if x is True:  # Don't do this
    print("x is True")

if x:  # Do this
    print("x is truthy")


def func():
    print("hello")


x = func()
print(x)
