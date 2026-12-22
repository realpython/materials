def my_function():
    return sum(range(100))


def test_my_function(benchmark):
    result = benchmark(my_function)  # noqa: F841
