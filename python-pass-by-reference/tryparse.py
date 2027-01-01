def tryparse(string, base=10):
    try:
        return int(string, base=base)
    except ValueError:
        return None


if __name__ == "__main__":
    if (n := tryparse("123")) is not None:
        print(n)

    if (n := tryparse("abc")) is None:
        print(n)

    # You can even do arithmetic!
    print(10 * tryparse("10"))

    # All the functionality of int() is available:
    print(10 * tryparse("0a", base=16))

    # You can also embed the check within the arithmetic expression!
    print(10 * (n if (n := tryparse("123")) is not None else 1))
    print(10 * (n if (n := tryparse("abc")) is not None else 1))
