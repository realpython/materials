numbers = [-2, -1, 0, 1, 2]


def extract_positive(numbers):
    positive_numbers = []
    for number in numbers:
        if number > 0:  # Filtering condition
            positive_numbers.append(number)
    return positive_numbers


print(extract_positive(numbers))

# Using a lambda function
positive_numbers = filter(lambda n: n > 0, numbers)
print(positive_numbers)
print(list(positive_numbers))


# Using a user-defined function
def is_positive(n):
    return n > 0


print(list(filter(is_positive, numbers)))
