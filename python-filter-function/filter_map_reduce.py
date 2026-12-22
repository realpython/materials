from functools import reduce

numbers = [1, 3, 10, 45, 6, 50]


def is_even(number):
    return number % 2 == 0


even_numbers = list(filter(is_even, numbers))
print(even_numbers)

# Combine filter() and map()
print(list(map(lambda n: n**2, even_numbers)))
print(list(map(lambda n: n**2, filter(is_even, numbers))))

# Combine filter() and reduce()
print(reduce(lambda a, b: a + b, even_numbers))
print(reduce(lambda a, b: a + b, filter(is_even, numbers)))
