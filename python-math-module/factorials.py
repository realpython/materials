import math
import timeit


def fact_loop(num):
    if num < 0:
        return 0
    if num == 0:
        return 1

    factorial = 1
    for i in range(1, num + 1):
        factorial = factorial * i
    return factorial


def fact_recursion(num):
    if num < 0:
        return 0
    if num == 0:
        return 1

    return num * fact_recursion(num - 1)


if __name__ == "__main__":
    print(fact_loop(7))
    print(fact_recursion(7))
    print(math.factorial(7))

    print(timeit.timeit("fact_loop(10)", globals=globals()))
    print(timeit.timeit("fact_recursion(10)", globals=globals()))
    print(timeit.timeit("math.factorial(10)", setup="import math"))
