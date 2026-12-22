import math


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True


# With a predicate function
numbers = [2, 3, 5, 7, 11]
print(all([is_prime(x) for x in numbers]))

numbers = [2, 4, 6, 8, 10]
print(all([is_prime(x) for x in numbers]))

# With a condition
numbers = [1, 2, 3]
print(all([number > 0 for number in numbers]))

numbers = [-2, -1, 0, 1, 2]
print(all([number > 0 for number in numbers]))

# With an empty iterable
numbers = []
print(all([number < 0 for number in numbers]))
print(all([number == 0 for number in numbers]))
print(all([number > 0 for number in numbers]))

# With generator expressions instead of list comprehensions
numbers = [2, 3, 5, 7, 11]
print(all(is_prime(x) for x in numbers))
print(all(number > 0 for number in numbers))
