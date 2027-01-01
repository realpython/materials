def square_dict(num_dict):
    # Dictionaries are mapping types.
    num_dict["n"] *= num_dict["n"]


def square_list(num_list):
    # Lists are both subscriptable and mutable.
    num_list[0] *= num_list[0]


if __name__ == "__main__":
    mt = {"n": 4}
    square_dict(mt)
    print(mt)

    sm = [4]
    square_list(sm)
    print(sm)

    # Lists, tuples, and strings are subscriptable. Sets are not.
    print([0, 1, 2][0], (0, 1, 2)[0], "012"[0])
    not_subscriptable = {0, 1, 2}
    try:
        print(not_subscriptable[0])
    except TypeError as error:
        print(f"TypeError: {error}")

    # Lists and sets are mutable. Tuples and strings are not.
    mutable = [0, 1, 2]
    mutable[0] = "x"
    print(mutable)

    for not_mutable in [(0, 1, 2), "012"]:
        try:
            not_mutable[0] = "x"
        except TypeError as error:
            print(f"TypeError: {error}")

    mutable = {0, 1, 2}
    mutable.remove(0)
    mutable.add(3)
    print(mutable)
