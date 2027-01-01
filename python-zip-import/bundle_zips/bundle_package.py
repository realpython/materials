"""Bundle the hello package into an importable ZIP file."""

import zipfile

with zipfile.PyZipFile("hello_pkg.zip", mode="w") as zip_pkg:
    zip_pkg.writepy("hello")

with zipfile.PyZipFile("hello_pkg.zip", mode="r") as zip_pkg:
    zip_pkg.printdir()
