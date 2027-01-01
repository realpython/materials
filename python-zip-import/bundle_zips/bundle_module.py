"""Bundle the hello.py module into an importable ZIP file."""

import zipfile

with zipfile.PyZipFile("hello.zip", mode="w") as zip_module:
    zip_module.writepy("hello.py")

with zipfile.PyZipFile("hello.zip", mode="r") as zip_module:
    zip_module.printdir()
