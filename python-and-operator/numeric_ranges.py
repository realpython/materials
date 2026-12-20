x = 5
print(x >= 0 and x <= 10)

x = 20
print(x >= 0 and x <= 10)


def is_between(number, start=0, end=10):
    return number >= start and number <= end


print(is_between(5))
print(is_between(20))
print(is_between(20, 10, 40))

# A common mistake: an always-false condition
for number in range(-100, 100):
    included = number < 0 and number > 10
    print(f"Is {number} included?", included)

# Chained comparisons
x = 5
print(0 < x < 10)

x = 20
print(0 < x < 10)

x = 5
y = 15
print(0 < x < 10 < y < 20)
# Equivalent and expression
print(0 < x and x < 10 and 10 < y and y < 20)

x = 10
y = 10
z = 10
print(x == y == z)
# Equivalent and expression
print(x == y and y == z)
