from functools import reduce
from math import prod
from operator import mul

numbers = [1, 2, 3, 4]

# Using a for loop
product = 1
for num in numbers:
    product *= num
print(product)


# Using a user-defined function
def my_prod(a, b):
    return a * b


print(my_prod(1, 2))
print(reduce(my_prod, numbers))

# Using a lambda function
print(reduce(lambda a, b: a * b, numbers))

# Using operator.mul()
print(mul(2, 2))
print(reduce(mul, numbers))

# Using math.prod()
print(prod(numbers))
