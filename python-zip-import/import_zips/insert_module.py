"""Import a module from a ZIP file placed at the start of sys.path."""

import sys
from pathlib import Path

HELLO_ZIP = (
    Path(__file__).resolve().parent.parent / "bundle_zips" / "hello.zip"
)

# Insert the hello.zip into sys.path
sys.path.insert(0, str(HELLO_ZIP))
print(sys.path[0])

# Import and use the code
import hello  # noqa: E402

hello.greet("Pythonista")
