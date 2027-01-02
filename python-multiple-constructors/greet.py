class Greeter:
    def say_hello(self):
        print("Hello, World")

    def say_hello(self):  # noqa: F811
        print("Hello, Pythonista")


if __name__ == "__main__":
    greeter = Greeter()
    greeter.say_hello()
    print([name for name in Greeter.__dict__ if name == "say_hello"])
