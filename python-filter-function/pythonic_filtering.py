numbers = [1, 3, 10, 45, 6, 50]


# Filtering function
def is_even(x):
    return x % 2 == 0


# Use filter()
print(list(filter(is_even, numbers)))

# Use a list comprehension
print([number for number in numbers if is_even(number)])

# Use filter() lazily
even_numbers = filter(is_even, numbers)
print(even_numbers)
print(list(even_numbers))

# Use a generator expression
even_numbers = (number for number in numbers if is_even(number))
print(even_numbers)
print(list(even_numbers))
