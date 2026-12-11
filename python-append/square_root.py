import math


def square_root(numbers):
    result = []
    for number in numbers:
        result.append(math.sqrt(number))
    return result


def square_root_comprehension(numbers):
    return [math.sqrt(number) for number in numbers]


def square_root_with_progress(numbers):
    result = []
    n = len(numbers)
    for i, number in enumerate(numbers):
        print(f"Processing number: {number}")
        result.append(math.sqrt(number))
        print(f"Completed: {int((i + 1) / n * 100)}%")
    return result


if __name__ == "__main__":
    numbers = [1, 4, 9, 16, 25, 36, 49, 64, 81]
    print(square_root(numbers))
    print(square_root_comprehension(numbers))
    print(square_root_with_progress(numbers))
