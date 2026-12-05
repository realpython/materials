from network_data import data


def find_line_by_number(data, number):
    matches = [line for line in data if line["number"] == number]
    if len(matches) > 0:
        return matches[0]
    else:
        raise ValueError(f"Line {number} does not exist.")


if __name__ == "__main__":
    print(find_line_by_number(data["network"]["lines"], 3))
