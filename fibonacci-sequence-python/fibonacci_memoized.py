cache = {0: 0, 1: 1}


def fibonacci_of(n):
    if n in cache:  # Base case
        return cache[n]
    # Compute and cache the Fibonacci number
    cache[n] = fibonacci_of(n - 1) + fibonacci_of(n - 2)  # Recursive case
    return cache[n]


if __name__ == "__main__":
    print([fibonacci_of(n) for n in range(15)])
