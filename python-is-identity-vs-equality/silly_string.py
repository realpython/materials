"""A str subclass whose == compares lengths instead of characters."""


class SillyString(str):
    # This method gets called when using == on the object
    def __eq__(self, other):
        print(f"comparing {self} to {other}")
        # Return True if self and other have the same length
        return len(self) == len(other)


if __name__ == "__main__":
    print("hello world" == "world hello")
    print("hello world" == SillyString("world hello"))
    print(SillyString("hello world") == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11])
