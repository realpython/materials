def my_function():
    return sum(range(100))


if __name__ == "__main__":
    import timeit

    print(
        timeit.timeit(
            "my_function()",
            setup="from __main__ import my_function",
            number=100,
        )
    )
