import pathlib
import sys
from collections import Counter

directory = sys.argv[1] if len(sys.argv) > 1 else "."
entries = pathlib.Path(directory).iterdir()
extensions = [entry.suffix for entry in entries if entry.is_file()]
print(Counter(extensions))
