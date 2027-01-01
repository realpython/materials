def example():
    lst = [1, 2, 3, 4]
    for i in lst:
        yield i


gen = example()
print(gen)
print(gen.__next__())
print(gen.__next__())
print(gen.__next__())
print(gen.__next__())
