"""Inspect, read, and close HTTPResponse objects."""

from pprint import pprint
from urllib.request import urlopen

URL = "https://www.example.com"


def show_headers():
    with urlopen(URL) as response:
        pass
    # Headers are still available after the response is closed
    pprint(response.headers.items())
    print(response.getheader("Server"))
    print(response.headers["Server"])


def close_explicitly():
    response = None
    try:
        response = urlopen(URL)
    except Exception as ex:
        print(ex)
    else:
        body = response.read()
        print(f"Read {len(body)} bytes")
    finally:
        if response is not None:
            response.close()


def read_in_chunks():
    with urlopen(URL) as response:
        print(response.read(50))
        print(response.read(50))
    # A closed response only returns empty bytes objects
    print(response.read(50))


def read_twice():
    with urlopen(URL) as response:
        first_read = response.read()
        second_read = response.read()
    print(len(first_read))
    print(len(second_read))


if __name__ == "__main__":
    show_headers()
    close_explicitly()
    read_in_chunks()
    read_twice()
