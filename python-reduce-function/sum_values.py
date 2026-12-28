from functools import reduce
from operator import add

numbers = [1, 2, 3, 4]

# Using a for loop
total = 0
for num in numbers:
    total += num
print(total)


# Using a user-defined function
def my_add(a, b):
    return a + b


print(my_add(1, 2))
print(reduce(my_add, numbers))

# Using a lambda function
print(reduce(lambda a, b: a + b, numbers))

# Using operator.add()
print(add(1, 2))
print(reduce(add, numbers))

# Using sum()
print(sum(numbers))
