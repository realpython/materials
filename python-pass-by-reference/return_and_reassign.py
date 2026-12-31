def square(n):
    # Accept an argument, return a value.
    return n * n


def greet(name, counter):
    # Return multiple values
    return f"Hi, {name}!", counter + 1


if __name__ == "__main__":
    x = 4
    # Later, reassign the return value:
    x = square(x)
    print(x)

    counter = 0
    # Later, reassign each return value by unpacking.
    greeting, counter = greet("Alice", counter)
    print(greeting, counter)
