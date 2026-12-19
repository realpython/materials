from statistics import StatisticsError, mean

data_points = [2, 3, 4, 2, 3, 6, 4, 2]
print(sum(data_points) / len(data_points))


def average(data_points):
    if (num_points := len(data_points)) == 0:
        raise ValueError("average requires at least one data point")
    return sum(data_points) / num_points


print(average([2, 3, 4, 2, 3, 6, 4, 2]))
try:
    average([])
except ValueError as error:
    print(f"ValueError: {error}")

# Using statistics.mean()
print(mean([2, 3, 4, 2, 3, 6, 4, 2]))
try:
    mean([])
except StatisticsError as error:
    print(f"StatisticsError: {error}")
