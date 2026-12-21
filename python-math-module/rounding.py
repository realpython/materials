import math

print(math.ceil(6))
print(math.ceil(-11))
print(math.ceil(4.23))
print(math.ceil(-11.453))

print(math.floor(4))
print(math.floor(-17))
print(math.floor(5.532))
print(math.floor(-6.432))

print(math.trunc(12.32))
print(math.trunc(-43.24))
print(math.trunc(12.32) == math.floor(12.32))
print(math.trunc(-43.24) == math.ceil(-43.24))
print(math.trunc(-12.3) == int(-12.3))
