import json
import os
import requests


def save_json(url, filename):
    if not os.path.exists(filename):
        with open(filename, mode="w", encoding="utf-8") as file:
            file.write(json.dumps(requests.get(url).json()))
    else:
        print("File already exists")


if __name__ == "__main__":
    save_json(
        "https://api.github.com/users/realpython/repos", "repositories.json"
    )
