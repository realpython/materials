from collections import UserString


class ReversibleString(UserString):
    def reverse(self):
        self.data = self.data[::-1]


if __name__ == "__main__":
    text = ReversibleString("Hello, World!")
    print(repr(text))

    # Reverse the string in place
    text.reverse()
    print(repr(text))

    # Support reverse iteration out of the box
    text = ReversibleString("Hello, World!")
    for char in reversed(text):
        print(char)
    print(repr(text))
