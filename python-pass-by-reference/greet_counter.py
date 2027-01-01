def main():
    counter = 0
    greeting, counter = greet("Alice", counter)
    print(f"{greeting}\nCounter is {counter}")
    greeting, counter = greet("Bob", counter)
    print(f"{greeting}\nCounter is {counter}")


def greet(name, counter):
    return f"Hi, {name}!", counter + 1


def multiple_return():
    return 1, 2


if __name__ == "__main__":
    main()
    t = multiple_return()
    print(t)
    x, y = multiple_return()
    print(x, y)
