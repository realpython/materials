import random

numbers = []
while sum(numbers) <= 21:
    numbers.append(random.randint(1, 10))

print(numbers)

print(numbers[len(numbers) - 1])
print(numbers[-1])  # A more Pythonic way to retrieve the last item

# You can use numbers.pop(-1) or numbers.pop()
print(numbers.pop(len(numbers) - 1))
print(numbers)
