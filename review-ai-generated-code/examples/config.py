import json


def load_config(path):
    """Load a JSON configuration file."""
    with open(path, encoding="utf-8") as file:
        return json.load(file)


if __name__ == "__main__":
    path = "missing.json"
    try:
        config = load_config(path)
    except Exception:
        config = {}
    # The file doesn't exist, but nothing tells you so
    print(config)
