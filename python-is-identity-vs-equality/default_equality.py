"""Show that == falls back to comparing identities without .__eq__()."""


class Dog:
    def __init__(self, name):
        self.name = name


if __name__ == "__main__":
    rex = Dog("Rex")
    other_rex = Dog("Rex")
    print(f"rex == other_rex: {rex == other_rex}")
    print(f"rex is other_rex: {rex is other_rex}")
    print(f"rex == rex: {rex == rex}")
