import cmath


def find_roots(a, b, c):
    """Return a tuple of complex numbers."""
    d = (b**2) - (4 * a * c)
    x1 = (-b + cmath.sqrt(d)) / (2 * a)
    x2 = (-b - cmath.sqrt(d)) / (2 * a)
    return x1, x2


if __name__ == "__main__":
    print(find_roots(1, 0, 1))
    print(1j**2 + 1)
    print((-1j) ** 2 + 1)
