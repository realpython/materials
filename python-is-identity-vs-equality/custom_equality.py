"""Compare Dog instances by name with a custom .__eq__() method."""


class Dog:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        if not isinstance(other, Dog):
            return NotImplemented
        return self.name == other.name


if __name__ == "__main__":
    print(f"Dog('Rex') == Dog('Rex'): {Dog('Rex') == Dog('Rex')}")
    print(f"Dog('Rex') != Dog('Fido'): {Dog('Rex') != Dog('Fido')}")
    print(f"Dog('Rex') == 'Rex': {Dog('Rex') == 'Rex'}")
    print(f"Dog is hashable: {Dog.__hash__ is not None}")
