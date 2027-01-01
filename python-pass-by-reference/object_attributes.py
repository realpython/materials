from collections import namedtuple
from types import SimpleNamespace


def square(instance):
    instance.n *= instance.n


class NS:
    n = 4


if __name__ == "__main__":
    # SimpleNamespace lets you set arbitrary attributes.
    ns = SimpleNamespace()
    ns.n = 4
    square(ns)
    print(ns.n)

    # The attributes of a named tuple are read-only.
    ReadOnlyNS = namedtuple("ReadOnlyNS", "n")
    ns = ReadOnlyNS(4)
    try:
        square(ns)
    except AttributeError as error:
        print(f"AttributeError: {error}")

    # Class attributes remain unchanged. An instance attribute is created.
    ns = NS()
    print(ns.n)
    square(ns)
    print(ns.n)  # Instance attribute is modified.
    print(NS.n)  # Class attribute remains unchanged.
