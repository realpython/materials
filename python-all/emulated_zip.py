def emulated_zip(*iterables):
    lists = [list(iterable) for iterable in iterables]
    while all(lists):
        yield tuple(current_list.pop(0) for current_list in lists)


if __name__ == "__main__":
    # The built-in zip()
    numbers = zip(["one", "two"], [1, 2])
    print(list(numbers))

    # The emulated version
    numbers = emulated_zip(["one", "two"], [1, 2])
    print(list(numbers))
