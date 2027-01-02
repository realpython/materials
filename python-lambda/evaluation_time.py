numbers = "one", "two", "three"


# A regular function that receives the loop variable as an argument
def wrap(n):
    def f():
        print(n)

    return f


funcs = []
for n in numbers:
    funcs.append(wrap(n))

for f in funcs:
    f()  # one, two, three

# A lambda that reads the loop variable from the enclosing scope
funcs = []
for n in numbers:
    funcs.append(lambda: print(n))

for f in funcs:
    f()  # three, three, three

# Binding the value at definition time with a default argument
funcs = []
for n in numbers:
    funcs.append(lambda n=n: print(n))

for f in funcs:
    f()  # one, two, three
