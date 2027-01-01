from decimal import Decimal
from fractions import Fraction
from itertools import islice


def continued_fraction(number):
    while True:
        yield (whole_part := int(number))
        fractional_part = Fraction(number) - whole_part
        try:
            number = Fraction(1, fractional_part)
        except ZeroDivisionError:
            break


def expand(coefficients):
    if len(coefficients) > 1:
        return coefficients[0] + Fraction(1, expand(coefficients[1:]))
    else:
        return Fraction(coefficients[0])


if __name__ == "__main__":
    print(list(continued_fraction(42)))
    print(list(continued_fraction(Fraction(3, 4))))

    pi = Decimal("3.14159265358979323846264338327950288419716939937510")
    sqrt2 = Decimal("1.41421356237309504880168872420969807856967187537694")
    phi = Decimal("1.61803398874989484820458683436563811772030917980576")
    numbers = {
        " π": pi,
        "√2": sqrt2,
        " φ": phi,
    }
    for label, number in numbers.items():
        print(label, list(islice(continued_fraction(number), 20)))

    coefficients = list(continued_fraction(3.14159))
    print(coefficients)
    print(float(expand(coefficients)))
