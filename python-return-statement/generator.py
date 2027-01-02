def gen():
    yield 1
    yield 2
    return 3


g = gen()
print(next(g))
print(next(g))
try:
    next(g)
except StopIteration as error:
    print(f"StopIteration: {error.value}")
