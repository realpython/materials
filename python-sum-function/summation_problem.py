from functools import reduce
from operator import add

numbers = [1, 2, 3, 4, 5]

# Using a for loop
total = 0
for number in numbers:
    total += number
print(total)


def sum_numbers(numbers):
    total = 0
    for number in numbers:
        total += number
    return total


print(sum_numbers([1, 2, 3, 4, 5]))
print(sum_numbers([]))


# Using recursion
def sum_numbers_recursive(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + sum_numbers_recursive(numbers[1:])


print(sum_numbers_recursive([1, 2, 3, 4, 5]))

# Using reduce()
print(reduce(add, [1, 2, 3, 4, 5]))
try:
    reduce(add, [])
except TypeError as error:
    print(f"TypeError: {error}")
print(reduce(lambda x, y: x + y, [1, 2, 3, 4, 5]))

# Using sum()
print(sum([1, 2, 3, 4, 5]))
print(sum([]))
