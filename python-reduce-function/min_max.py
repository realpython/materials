from functools import reduce

numbers = [3, 5, 2, 4, 7, 1]

# Using a for loop
min_value, *rest = numbers
for num in rest:
    if num < min_value:
        min_value = num
print(min_value)

max_value, *rest = numbers
for num in rest:
    if num > max_value:
        max_value = num
print(max_value)

# Unpacking the first value and the rest
min_value, *rest = numbers
print(min_value)
print(rest)


# Using user-defined functions
def my_min_func(a, b):
    return a if a < b else b


def my_max_func(a, b):
    return a if a > b else b


print(reduce(my_min_func, numbers))
print(reduce(my_max_func, numbers))

# Using lambda functions
print(reduce(lambda a, b: a if a < b else b, numbers))
print(reduce(lambda a, b: a if a > b else b, numbers))

# Using min() and max()
print(min(numbers))
print(max(numbers))
