def divide_lbyl(a, b, default=None):
    if b == 0:  # Exceptional situation
        print("zero division detected")  # Error handling
        return default
    return a / b  # Most common situation


def divide_eafp(a, b, default=None):
    try:
        return a / b  # Most common situation
    except ZeroDivisionError:  # Exceptional situation
        print("zero division detected")  # Error handling
        return default


if __name__ == "__main__":
    for divide in (divide_lbyl, divide_eafp):
        print(divide.__name__)
        print(divide(8, 2))
        print(divide(8, 0))
        print(divide(8, 0, default=0))
