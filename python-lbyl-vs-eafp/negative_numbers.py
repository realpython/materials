def with_isdigit(value):
    if value.isdigit():
        number = int(value)
    else:
        number = 0
    return number


def with_isnumeric(value):
    if value.isnumeric():
        number = int(value)
    else:
        number = 0
    return number


def with_eafp(value):
    try:
        number = int(value)
    except ValueError:
        number = 0
    return number


if __name__ == "__main__":
    for convert in (with_isdigit, with_isnumeric, with_eafp):
        print(convert.__name__)
        print(convert("42"))
        print(convert("-42"))
