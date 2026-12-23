def get_value_lbyl(data_dict):
    if "possible_key" in data_dict:
        value = data_dict["possible_key"]
    else:
        value = "missing key handled"
    return value


def get_value_eafp(data_dict):
    try:
        value = data_dict["possible_key"]
    except KeyError:
        value = "missing key handled"
    return value


if __name__ == "__main__":
    for get_value in (get_value_lbyl, get_value_eafp):
        print(get_value.__name__)
        print(get_value({"possible_key": 42}))
        print(get_value({}))
