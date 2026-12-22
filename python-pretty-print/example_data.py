"""Fetch the mock user data that the other scripts pretty-print."""

import json
from urllib import request

USERS_URL = "https://jsonplaceholder.typicode.com/users"


def get_users():
    with request.urlopen(USERS_URL) as response:
        return json.loads(response.read())


if __name__ == "__main__":
    print(get_users())
