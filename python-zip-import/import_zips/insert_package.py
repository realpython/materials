"""Import a package from a ZIP file placed at the start of sys.path."""

import sys
from pathlib import Path

HELLO_PKG_ZIP = (
    Path(__file__).resolve().parent.parent / "bundle_zips" / "hello_pkg.zip"
)

sys.path.insert(0, str(HELLO_PKG_ZIP))

from hello import hello  # noqa: E402

hello.greet("Pythonista")
