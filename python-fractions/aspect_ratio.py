from fractions import Fraction


def aspect_ratio(width, height, max_denominator=10):
    if height > width:
        width, height = height, width
    ratio = Fraction(width, height).limit_denominator(max_denominator)
    return f"{ratio.numerator}:{ratio.denominator}"


if __name__ == "__main__":
    print(repr(Fraction(2560, 1440)))
    print(repr(Fraction(1360, 768)))
    print(repr(Fraction(1360, 768).limit_denominator(10)))
    print(repr(aspect_ratio(1080, 2400)))
    print(repr(aspect_ratio(2400, 1080)))
    print(repr(aspect_ratio(Fraction("22.2"), Fraction("14.8"))))
