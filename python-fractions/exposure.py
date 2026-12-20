from fractions import Fraction
from math import log2, trunc


def exposure_value(f_stop, exposure_time, iso_speed):
    return log2(f_stop**2 / exposure_time) - log2(iso_speed / 100)


if __name__ == "__main__":
    exposure_time = Fraction(1, 200)
    precision = 1_000_000
    print(trunc(log2(Fraction(1, exposure_time)) * precision))

    shutter_speed = Fraction(7643856, 1_000_000)
    print(repr(Fraction(1, round(2**shutter_speed))))

    print(
        exposure_value(
            f_stop=Fraction(28, 5),
            exposure_time=Fraction(1, 750),
            iso_speed=400,
        )
    )
    print(exposure_value(f_stop=5.6, exposure_time=1 / 750, iso_speed=400))
