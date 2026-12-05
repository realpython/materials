import os
import pathlib
import shutil
import stat
import sys
from pathlib import Path

# Start from a clean slate so that the script can run more than once.
for name in ["example_directory", "2018"]:
    shutil.rmtree(name, ignore_errors=True)

# Create a single directory
os.mkdir("example_directory/")

p = Path("example_directory")
try:
    p.mkdir()
except FileExistsError as exc:
    print(exc)

p.mkdir(exist_ok=True)

# Create a directory tree with a restricted mode for the leaf directory
os.makedirs("2018/10/05", mode=0o770)
for path in ["2018", "2018/10", "2018/10/05"]:
    print(stat.filemode(os.stat(path).st_mode), path)

# Python 3.15 added parent_mode for the intermediate directories
if sys.version_info >= (3, 15):
    shutil.rmtree("2018")
    os.makedirs("2018/10/05", mode=0o770, parent_mode=0o770)
    for path in ["2018", "2018/10", "2018/10/05"]:
        print(stat.filemode(os.stat(path).st_mode), path)

# Create a directory tree with pathlib
shutil.rmtree("2018")
p = pathlib.Path("2018/10/05")
p.mkdir(parents=True)
print(f"Created {p}")

# Clean up
shutil.rmtree("example_directory")
shutil.rmtree("2018")
