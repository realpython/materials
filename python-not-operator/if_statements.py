import math


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


# Work with prime numbers only
number = 3
if is_prime(number):
    print(f"{number} is prime")

# Work with composite numbers only
number = 8
if not is_prime(number):
    print(f"{number} is composite")

x = 30

# Use the "and" operator
if x >= 20 and x < 40:
    print(f"{x} is inside")

# Chain comparison operators
if 20 <= x < 40:
    print(f"{x} is inside")

x = 50

if x < 20 or x >= 40:
    print(f"{x} is outside")

# Reuse the chained logic
if not (20 <= x < 40):
    print(f"{x} is outside")
