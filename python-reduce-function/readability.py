from functools import reduce


# Using reduce() and a lambda function
def sum_even_with_reduce(it):
    return reduce(lambda x, y: x + y if y % 2 == 0 else x, it, 0)


print(sum_even_with_reduce([1, 2, 3, 4]))


# Using sum() and a generator expression
def sum_even(iterable):
    return sum(num for num in iterable if num % 2 == 0)


print(sum_even([1, 2, 3, 4]))
