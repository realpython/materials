from functools import reduce
from itertools import accumulate
from operator import add, mul

numbers = [1, 2, 3, 4]

# Accumulated sums
print(list(accumulate(numbers)))
print(reduce(add, numbers))

# Accumulated products
print(list(accumulate(numbers, mul)))
print(reduce(mul, numbers))

# Using an initial value
print(list(accumulate(numbers, initial=100)))
print(reduce(add, numbers, 100))
