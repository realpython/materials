def all_true(iterable):
    for item in iterable:
        if not item:
            return False
    return True


if __name__ == "__main__":
    bool_exps = [
        5 > 2,
        1 == 1,
        42 < 50,
    ]
    print(all_true(bool_exps))

    objects = ["Hello!", 42, {}]
    print(all_true(objects))

    general_expressions = [
        5**2,
        42 - 3,
        int("42"),
    ]
    print(all_true(general_expressions))

    empty = []
    print(all_true(empty))
