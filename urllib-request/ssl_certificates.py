"""Trigger a certificate error, then connect with certifi's certificates."""

import ssl
from urllib.error import URLError
from urllib.request import urlopen

import certifi

try:
    urlopen("https://superfish.badssl.com/")
except URLError as error:
    print(error)

# Skipping verification makes the connection insecure. Don't do this in
# real code!
unverified_context = ssl._create_unverified_context()
with urlopen(
    "https://superfish.badssl.com/", context=unverified_context
) as response:
    print(response)

certifi_context = ssl.create_default_context(cafile=certifi.where())
with urlopen(
    "https://sha256.badssl.com/", context=certifi_context
) as response:
    print(response)
