class Foo:
    pass


obj = Foo()
print(obj.__class__)
print(type(obj))
print(obj.__class__ is type(obj))

n = 5
d = {"x": 1, "y": 2}
x = Foo()
for obj in (n, d, x):
    print(type(obj) is obj.__class__)

print(type(x))
print(type(Foo))

for t in int, float, dict, list, tuple:
    print(type(t))

print(type(type))
