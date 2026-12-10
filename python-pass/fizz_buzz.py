def save_to_file(data, fname):
    pass  # TODO: fill this later


def get_and_save_middle(data, fname):
    middle = data[len(data) // 3 : 2 * len(data) // 3]
    save_to_file(middle, fname)
    return middle


def fizz_buzz_scaffold(idx):
    if idx % 15 == 0:
        pass  # Fizz-Buzz
    elif idx % 3 == 0:
        pass  # Fizz
    elif idx % 5 == 0:
        pass  # Buzz
    else:
        pass  # Idx


def fizz_buzz(idx):
    if idx % 15 == 0:
        return "fizz-buzz"
    elif idx % 3 == 0:
        return "fizz"
    elif idx % 5 == 0:
        return "buzz"
    else:
        return str(idx)


class Candy:
    pass


if __name__ == "__main__":
    print(get_and_save_middle("abcdefghi", "middle.txt"))
    fizz_buzz_scaffold(15)
    for idx in range(1, 16):
        print(fizz_buzz(idx))
    print(Candy())
