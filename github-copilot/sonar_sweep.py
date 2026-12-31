def solve(measurements):
    count = 0
    for i in range(1, len(measurements)):
        if measurements[i] > measurements[i - 1]:
            count += 1
    return count


def solve_one_liner(measurements):
    return sum(1 for x, y in zip(measurements, measurements[1:]) if y - x > 0)


if __name__ == "__main__":
    report = [199, 200, 208, 210, 200, 207, 240, 269, 260, 263]
    print(solve(report))
    print(solve_one_liner(report))
