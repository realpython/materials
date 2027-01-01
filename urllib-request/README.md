# Python's urllib.request for HTTP Requests

This folder contains the sample code for the Real Python tutorial [Python's urllib.request for HTTP Requests](https://realpython.com/urllib-request/).

## Setup

Create and activate a virtual environment, then install the pinned dependency:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Only `ssl_certificates.py` needs `certifi`. All the other scripts use nothing but the standard library.

## Usage

Run any script on its own. They all make live requests, so you need an internet connection:

```console
(venv) $ python basic_requests.py
```

| File | What it shows |
| --- | --- |
| `basic_requests.py` | GET requests for an HTML page and for JSON data |
| `http_response.py` | Inspecting headers, and reading and closing an `HTTPResponse` |
| `character_encodings.py` | Turning bytes into strings, files, and dictionaries |
| `request.py` | The finished `make_request()` function with error handling, headers, and POST data |
| `status_codes.py` | `200` and `403` responses, and a custom `User-Agent` |
| `ssl_certificates.py` | Triggering `CERTIFICATE_VERIFY_FAILED` and connecting with `certifi` |
| `authenticated_request.py` | Sending a bearer token |
| `post_requests.py` | POST requests with form data and with JSON |

To play with `make_request()` in the REPL, run `request.py` in interactive mode:

```console
(venv) $ python -i request.py
```

The scripts rely on public test servers, such as `httpbin.org` and `badssl.com`. If one of them is down or slow, then try again later. `character_encodings.py` writes `example.html` and `google.html` to the current directory.
