"""Simulate pointers with mutable types: a list and a dict."""


def add_one(x):
    x[0] += 1


y = [2337]
add_one(y)
print(f"{y[0] = }")

z = (2337,)
try:
    add_one(z)
except TypeError as error:
    print(f"TypeError: {error}")

counters = {"func_calls": 0}


def bar():
    counters["func_calls"] += 1


def foo():
    counters["func_calls"] += 1
    bar()


foo()
print(f"{counters['func_calls'] = }")
