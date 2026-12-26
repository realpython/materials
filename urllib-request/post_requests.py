"""Send POST requests with form data and with JSON."""

import json
from urllib.parse import urlencode

from request import make_request

URL = "https://httpbin.org/anything"
post_dict = {"Title": "Hello World", "Name": "Real Python"}


def post_form_data():
    url_encoded_data = urlencode(post_dict)
    print(url_encoded_data)
    post_data = url_encoded_data.encode("utf-8")
    return make_request(URL, data=post_data)


def post_json():
    json_string = json.dumps(post_dict)
    print(json_string)
    post_data = json_string.encode("utf-8")
    return make_request(
        URL,
        data=post_data,
        headers={"Content-Type": "application/json"},
    )


if __name__ == "__main__":
    for post in (post_form_data, post_json):
        result = post()
        if result is not None:
            body, response = result
            print(body.decode("utf-8"))
