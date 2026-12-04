def return_42():
    return 42  # An explicit return statement


def get_even(numbers):
    return [num for num in numbers if not num % 2]


def mean(sample):
    return sum(sample) / len(sample)


num = return_42()
print(num)
print(return_42() * 2)
print(return_42() + 5)
print(get_even([1, 2, 3, 4, 5, 6]))
print(mean([1, 2, 3, 4]))
