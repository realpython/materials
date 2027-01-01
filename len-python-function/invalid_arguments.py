import random

numbers = [random.randint(1, 20) for _ in range(20)]
print(len(numbers))

numbers_iterator = iter(numbers)
numbers_generator = (random.randint(1, 20) for _ in range(20))

for obj in [5, 5.5, True, 5 + 2j, numbers_iterator, numbers_generator]:
    try:
        len(obj)
    except TypeError as error:
        print(f"TypeError: {error}")
