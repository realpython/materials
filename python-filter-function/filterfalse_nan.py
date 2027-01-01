from itertools import filterfalse
import math
import statistics as st

numbers = [1, 3, 10, 45, 6, 50]


def is_even(number):
    return number % 2 == 0


print(list(filterfalse(is_even, numbers)))

sample = [10.1, 8.3, 10.4, 8.8, float("nan"), 7.2, float("nan")]
print(st.mean(sample))
print(st.mean(filterfalse(math.isnan, sample)))
