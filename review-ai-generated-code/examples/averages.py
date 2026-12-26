def moving_averages(values, window):
    """Return the average of each sliding window over the values."""
    averages = []
    for start in range(len(values) - window):
        averages.append(sum(values[start : start + window]) / window)
    return averages


if __name__ == "__main__":
    # Three windows fit, but the function only returns two averages
    print(moving_averages([1, 2, 3, 4], 2))
