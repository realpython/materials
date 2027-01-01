import random

numbers = [random.randint(1, 20) for _ in range(20)]
print(numbers)

unique_numbers = set(numbers)
print(unique_numbers)
print(len(unique_numbers))

print(len({"James": 10, "Mary": 12, "Robert": 11}))
print(len({}))
