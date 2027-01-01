def find_roots(a, b, c):
    d = b**2 - 4 * a * c
    if d < 0:
        return None
    elif d == 0:
        return -b / (2 * a)
    else:
        return (-b + d**0.5) / (2 * a), (-b - d**0.5) / (2 * a)


if __name__ == "__main__":
    print(find_roots(1, 2, -3))
    print(find_roots(1, 0, 1))
