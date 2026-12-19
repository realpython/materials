# Exploring HTTPS With Python

This folder provides the code examples for the Real Python tutorial [Exploring HTTPS With Python](https://realpython.com/python-https/).

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

You need Python 3.10 or later. uWSGI compiles from source, so it needs a C compiler and the OpenSSL development headers (`build-essential` and `libssl-dev` on Debian-based Linux). uWSGI doesn't support Windows natively, so run the examples inside WSL on Windows.

## Usage

### Plain HTTP

Start the server and query it with the client:

```sh
(venv) $ uwsgi --http-socket 127.0.0.1:5683 --mount /=server:app
```

```sh
(venv) $ SECRET_URL="http://127.0.0.1:5683" python client.py
The secret message is: fluffy tail
```

### Symmetric Encryption With Fernet

Start the server with a Fernet key and query it with the matching client:

```sh
(venv) $ uwsgi --http-socket 127.0.0.1:5683 \
    --env SECRET_KEY="8jtTR9QcD-k3RO9Pcd5ePgmTu_itJQt9WKQPzqjrcoM=" \
    --mount /=symmetric_server:app
```

```sh
(venv) $ SECRET_KEY="8jtTR9QcD-k3RO9Pcd5ePgmTu_itJQt9WKQPzqjrcoM=" python symmetric_client.py
The secret message is: b'fluffy tail'
```

### HTTPS With Your Own Certificate Authority

`pki_helpers.py` holds the functions from the tutorial. Run `create_certificates.py` to generate the CA, the server's key pair, and the signed server certificate. Enter `secret_password` when the script asks for the CA's password:

```sh
(venv) $ python create_certificates.py
```

Then start the HTTPS server. uWSGI asks for the server key's pass phrase, which is `serverpassword`:

```sh
(venv) $ uwsgi \
    --master \
    --https localhost:5683,\
            server-public-key.pem,\
            server-private-key.pem \
    --mount /=server:app
```

Finally, query the server with the client that trusts your CA. In the tutorial, this is the final version of `client.py`:

```sh
(venv) $ python https_client.py
The secret message is: fluffy tail
```

## Author

- **Logan Jones**

## License

Distributed under the MIT license. See `LICENSE` in the repository root for more information.
