"""Load a module from a ZIP file with zipimport, without using sys.path."""

import importlib.util
from pathlib import Path
from zipimport import zipimporter

HELLO_ZIP = (
    Path(__file__).resolve().parent.parent / "bundle_zips" / "hello.zip"
)

importer = zipimporter(str(HELLO_ZIP))
print(importer.is_package("hello"))
print(importer.get_filename("hello"))

spec = importer.find_spec("hello")
hello = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hello)
print(hello.__file__)

hello.greet("Pythonista")
