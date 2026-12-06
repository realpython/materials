import instaviz


def foo():
    a = 2**4
    b = 1 + 5  # noqa: F841 (shows constant folding)
    c = [1, 4, 6]
    for i in c:
        print(i)
    else:
        print(a)
    return c


instaviz.show(foo)
