def variance(data, ddof=0):
    n = len(data)
    mean = sum(data) / n
    total_square_dev = sum((x - mean) ** 2 for x in data)
    return total_square_dev / (n - ddof)


print(variance([3, 4, 7, 5, 6, 2, 9, 4, 1, 3]))
