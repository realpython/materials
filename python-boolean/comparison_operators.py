# Equality and inequality
print(1 == 1)
print(1 == 1.0)
print(1 == 2)
print(1 != 2)
print(1 != (1 + 0.0))

# Order comparisons
try:
    {1: 3} < {2: 4}
except TypeError as error:
    print(f"TypeError: {error}")

try:
    1 <= "1"
except TypeError as error:
    print(f"TypeError: {error}")

print(1 <= 1)
print(1 < 1)
print(2 > 3)
print(2 >= 2)

# The is operator
x = []
y = []
print(x is x)
print(x is not x)
print(x is y)
print(x is not y)

# The in operator
small_even = [2, 4]
print(1 in small_even)
print(2 in small_even)
print(10 in small_even)
print("e" in "hello beautiful world")
print("x" in "hello beautiful world")
print("beautiful" in "hello beautiful world")
print("belle" in "hello beautiful world")

# Chaining comparison operators
print(1 < 2 < 3)
print(1 < 2 and 2 < 3)
print(1 < 3 < 2)
print(1 < 3 and 3 < 2)
print(1 < 2 < 1)
print(1 == 1.0 < 0.5)
print(1 == 1.0 == True)
print(1 < 3 > 2)
print(1 < 2 < 3 < 4 < 5)

# Short-circuit chain evaluation
try:
    2 < "2"
except TypeError as error:
    print(f"TypeError: {error}")
print(3 < 2 < "2")
print(3 < 2 < (1 // 0))


def foo():
    print("I'm foo")
    return 1


print(0 < foo() < 2)
print((0 < foo()) and (foo() < 2))

hours_worked = 5
print(1 <= hours_worked <= 25)

# Mixing operators and chaining
a = 0
print(a is a < 1)
print((a is a) < 1)
print(a is (a < 1))
print(a < 1)
print("b" in "aba" in "cabad" < "cabae")

greeting = "hello"
quality = "good"
end_greeting = "farewell"
print(greeting is not quality not in end_greeting)
