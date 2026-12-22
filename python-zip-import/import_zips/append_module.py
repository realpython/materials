"""Import a function from a ZIP file placed at the end of sys.path."""

import sys
from pathlib import Path

HELLO_ZIP = (
    Path(__file__).resolve().parent.parent / "bundle_zips" / "hello.zip"
)

sys.path.append(str(HELLO_ZIP))

# The hello.zip file is at the end of sys.path
print(sys.path[-1])

from hello import greet  # noqa: E402

greet("Pythonista")
