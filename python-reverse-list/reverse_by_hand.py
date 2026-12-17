digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]


def reversed_list_concatenation(a_list):
    result = []
    for item in a_list:
        result = [item] + result
    return result


def reversed_list_insert(a_list):
    result = []
    for item in a_list:
        result.insert(0, item)
    return result


def reversed_list_recursive(a_list):
    if len(a_list) == 0:  # Base case
        return a_list
    else:
        # Recursive case
        return reversed_list_recursive(a_list[1:]) + a_list[:1]


def reversed_list_comprehension(a_list):
    last_index = len(a_list) - 1
    return [a_list[i] for i in range(last_index, -1, -1)]


if __name__ == "__main__":
    print(reversed_list_concatenation(digits))
    print(reversed_list_insert(digits))
    print(reversed_list_recursive(digits))
    print(reversed_list_comprehension(digits))
