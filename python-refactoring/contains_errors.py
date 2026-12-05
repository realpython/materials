def contains_errors_nested(data):
    if isinstance(data, list):
        for item in data:
            if isinstance(item, str):
                if item == "error":
                    return True
    return False


def contains_errors(data):
    if not isinstance(data, list):
        return False
    return "error" in data


if __name__ == "__main__":
    samples = [["ok", "error"], ["ok", 42], "error", [], [1, "error", None]]
    for sample in samples:
        nested = contains_errors_nested(sample)
        flat = contains_errors(sample)
        print(f"{sample!r}: nested={nested}, flat={flat}")
