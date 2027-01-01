import math
import timeit

print(math.pow(2, 5))
print(math.pow(5, 2.4))

print(math.pow(1.0, 3))
print(math.pow(4, 0.0))
print(math.pow(-4, 0.0))
print(math.pow(math.nan, 0.0))
print(math.pow(0.0, 2))
print(math.pow(0.0, 2.3))

print(3**2)
print(2**3.3)

print(pow(3, 2))
print(pow(2, 3.3))
print(pow(32, 6, 5))
print((32**6) % 5 == pow(32, 6, 5))

print(timeit.timeit("10 ** 308"))
print(timeit.timeit("pow(10, 308)"))
print(timeit.timeit("math.pow(10, 308)", setup="import math"))
