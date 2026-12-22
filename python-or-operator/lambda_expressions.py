# Running two expressions in a lambda with the or operator
lambda_func = lambda hello, world: print(hello, end=" ") or print(world)  # noqa: E731
lambda_func("Hello", "World!")

result = lambda_func("Hello", "World!")
print(result)
