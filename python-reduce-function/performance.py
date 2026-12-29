from timeit import timeit


# Using a user-defined function
def add(a, b):
    return a + b


use_add = "functools.reduce(add, range(100))"
print(timeit(use_add, "import functools", globals={"add": add}))

# Using a lambda expression
use_lambda = "functools.reduce(lambda x, y: x + y, range(100))"
print(timeit(use_lambda, "import functools"))

# Using operator.add()
use_operator_add = "functools.reduce(operator.add, range(100))"
print(timeit(use_operator_add, "import functools, operator"))

# Using sum()
print(timeit("sum(range(100))"))
