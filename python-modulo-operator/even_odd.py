def is_even(num):
    return num % 2 == 0


def is_odd(num):
    return num % 2 != 0


if __name__ == "__main__":
    for number in [-3, -2, 0, 7, 10]:
        print(f"{number}: is_even={is_even(number)}, is_odd={is_odd(number)}")

    print(-3 % 2)
    print(3 % -2)
