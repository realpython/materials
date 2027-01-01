"""Turn the bytes of a response into strings, files, and dictionaries."""

import json
from urllib.request import urlopen


def bytes_to_string():
    with urlopen("https://www.example.com") as response:
        body = response.read()
    character_set = response.headers.get_content_charset()
    print(character_set)
    decoded_body = body.decode(character_set)
    print(decoded_body[:30])


def bytes_to_file():
    with urlopen("https://www.example.com") as response:
        body = response.read()
    with open("example.html", mode="wb") as html_file:
        print(html_file.write(body))


def bytes_to_utf8_file():
    with urlopen("https://www.google.com") as response:
        body = response.read()
    character_set = response.headers.get_content_charset()
    print(character_set)
    content = body.decode(character_set)
    with open("google.html", encoding="utf-8", mode="w") as file:
        print(file.write(content))


def bytes_to_dictionary():
    with urlopen("https://httpbin.org/json") as response:
        body = response.read()
    character_set = response.headers.get_content_charset()
    print(character_set)
    print(json.loads(body))


if __name__ == "__main__":
    bytes_to_string()
    bytes_to_file()
    bytes_to_utf8_file()
    bytes_to_dictionary()
