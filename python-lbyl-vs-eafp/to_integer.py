def to_integer_lbyl(value):
    if value.isdigit():
        return int(value)
    return None


def to_integer_eafp(value):
    try:
        return int(value)
    except ValueError:
        return None


if __name__ == "__main__":
    for to_integer in (to_integer_lbyl, to_integer_eafp):
        print(to_integer.__name__)
        print(to_integer("42"))
        print(to_integer("one") is None)
