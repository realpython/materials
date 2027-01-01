"""Create the certificate authority and server certificate from the tutorial.

This script runs the same steps as the Python REPL sessions in the article:

1. Generate the CA's private key and self-signed public key.
2. Generate the server's private key and certificate signing request (CSR).
3. Load the CSR and the CA's keys, then sign the CSR to create the server's
   public key.

Like the article, it asks for the CA's password when it loads the CA's
private key. The password is "secret_password".
"""

from getpass import getpass

from cryptography import x509
from cryptography.hazmat.primitives import serialization

from pki_helpers import (
    generate_csr,
    generate_private_key,
    generate_public_key,
    sign_csr,
)

# Become a Certificate Authority
private_key = generate_private_key("ca-private-key.pem", "secret_password")
print(private_key)
ca_public_key = generate_public_key(
    private_key,
    filename="ca-public-key.pem",
    country="US",
    state="Maryland",
    locality="Baltimore",
    org="My CA Company",
    hostname="my-ca.com",
)
print(ca_public_key)

# Create the server's private key and CSR
server_private_key = generate_private_key(
    "server-private-key.pem", "serverpassword"
)
print(server_private_key)
csr = generate_csr(
    server_private_key,
    filename="server-csr.pem",
    country="US",
    state="Maryland",
    locality="Baltimore",
    org="My Company",
    alt_names=["localhost"],
    hostname="my-site.com",
)
print(csr)

# Load the CSR and the CA's keys, then sign the CSR
with open("server-csr.pem", "rb") as csr_file:
    csr = x509.load_pem_x509_csr(csr_file.read())

with open("ca-public-key.pem", "rb") as ca_public_key_file:
    ca_public_key = x509.load_pem_x509_certificate(ca_public_key_file.read())

with open("ca-private-key.pem", "rb") as ca_private_key_file:
    ca_private_key = serialization.load_pem_private_key(
        ca_private_key_file.read(),
        getpass().encode("utf-8"),
    )

sign_csr(csr, ca_public_key, ca_private_key, "server-public-key.pem")
print("Wrote server-public-key.pem")
