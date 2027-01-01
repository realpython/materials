import math
from fractions import Fraction
from itertools import count, islice


def approximate(number):
    history = set()
    for max_denominator in count(1):
        fraction = Fraction(number).limit_denominator(max_denominator)
        if fraction not in history:
            history.add(fraction)
            yield fraction


if __name__ == "__main__":
    for fraction in islice(approximate(math.pi), 10):
        print(f"{str(fraction):>7}", "→", float(fraction))
