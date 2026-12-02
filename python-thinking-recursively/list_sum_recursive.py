def list_sum_recursive(input_list):
    # Base case
    if input_list == []:
        return 0

    # Recursive case
    # Decompose the list into its head and a smaller list,
    # because a list is defined in terms of a smaller list
    else:
        head = input_list[0]
        smaller_list = input_list[1:]
        return head + list_sum_recursive(smaller_list)


if __name__ == "__main__":
    print(list_sum_recursive([1, 2, 3]))
