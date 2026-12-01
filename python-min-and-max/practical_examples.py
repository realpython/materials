import math
import timeit

# Removing the smallest and largest numbers in a list
sample = [4, 5, 7, 6, -12, 4, 42]
sample.remove(min(sample))
print(sample)
sample.remove(max(sample))
print(sample)

# Building lists of minimum and maximum values
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print([min(x) for x in matrix])
print([max(x) for x in matrix])

# Clipping values to the edges of an interval
upper = 100
numbers = [42, 78, 200, -230, 25, 142]
print([min(number, upper) for number in numbers])

lower = 10
numbers = [42, 78, 200, -230, 25, 142]
print([max(number, lower) for number in numbers])

lower, upper = 10, 100
numbers = [42, 78, 100, -230, 25, 142]
print([max(min(number, upper), lower) for number in numbers])

# Finding the closest points
point_pairs = [
    ((12, 5), (9, 4)),
    ((2, 5), (3, 7)),
    ((4, 11), (15, 2)),
]
print(min(point_pairs, key=lambda points: math.dist(*points)))

# Identifying cheap and expensive products
prices = {
    "banana": 1.20,
    "pineapple": 0.89,
    "apple": 1.57,
    "grape": 2.45,
}
print(min(prices.items(), key=lambda item: item[1]))
print(max(prices.items(), key=lambda item: item[1]))


# Finding coprime integer numbers
def are_coprime(a, b):
    for i in range(2, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            return False
    return True


print(are_coprime(2, 3))
print(are_coprime(2, 4))

# Timing different implementations of your code
print(
    min(
        timeit.repeat(
            stmt="[i ** 2 for i in range(100)]",
            number=1000,
            repeat=3,
        )
    )
)
print(
    min(
        timeit.repeat(
            stmt="list(map(lambda i: i ** 2, range(100)))",
            number=1000,
            repeat=3,
        )
    )
)
