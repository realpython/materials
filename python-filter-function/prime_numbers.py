import math


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


print(is_prime(5))
print(is_prime(12))
print(list(filter(is_prime, range(1, 51))))
