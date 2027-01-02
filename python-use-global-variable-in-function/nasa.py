import webbrowser

import requests

BASE_URL = "https://science.nasa.gov/wp-json/wp/v2"
TIMEOUT = 3


def load_earth_image(date):
    day = date.replace("-", "")[2:]
    endpoint = f"{BASE_URL}/apod-basic/{day}"
    try:
        response = requests.get(endpoint, timeout=TIMEOUT)
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to API: {e}")
        return

    try:
        url = response.json()["hdurl"]
    except KeyError:
        print(f"No image available on {date}")
        return

    webbrowser.open(url)
