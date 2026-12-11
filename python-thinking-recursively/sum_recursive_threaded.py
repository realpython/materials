def sum_recursive(current_number, accumulated_sum):
    # Base case
    # Return the final state
    if current_number == 11:
        return accumulated_sum

    # Recursive case
    # Thread the state through the recursive call
    else:
        return sum_recursive(
            current_number + 1, accumulated_sum + current_number
        )


if __name__ == "__main__":
    # Pass the initial state
    print(sum_recursive(1, 0))
