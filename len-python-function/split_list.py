import random

numbers = [random.randint(1, 10) for _ in range(10)]
print(numbers)

first_half = numbers[: len(numbers) // 2]
second_half = numbers[len(numbers) // 2 :]

print(first_half)
print(second_half)
