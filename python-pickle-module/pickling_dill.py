import dill

square = lambda x: x * x  # noqa: E731
my_pickle = dill.dumps(square)
print(my_pickle)
