import os
import shutil
import sys
import tarfile
import time
from pathlib import Path

# Work inside a scratch folder with a few sample files to archive.
shutil.rmtree("tar_workspace", ignore_errors=True)
os.mkdir("tar_workspace")
os.chdir("tar_workspace")
for name in [
    "app.py",
    "config.py",
    "CONTRIBUTING.rst",
    "CONTRIBUTORS.md",
    "README.md",
    "tests.py",
    "foo.bar",
]:
    Path(name).write_text(f"# {name}\n")

with tarfile.open("example.tar", mode="w") as tar:
    for name in ["CONTRIBUTING.rst", "README.md", "app.py"]:
        tar.add(name)
for name in ["CONTRIBUTING.rst", "README.md"]:
    os.remove(name)

# Opening TAR archives
with tarfile.open("example.tar", "r") as tar_file:
    print(tar_file.getnames())

tar = tarfile.open("example.tar", mode="r")
print(tar.getnames())

for entry in tar.getmembers():
    print(entry.name)
    print(" Modified:", time.ctime(entry.mtime))
    print(" Size    :", entry.size, "bytes")
    print()

# Extracting files from a TAR archive. Python 3.14 and later apply the
# "data" extraction filter by default. On 3.12 and 3.13, pass it yourself.
extract_options = {} if sys.version_info >= (3, 14) else {"filter": "data"}
tar.extract("README.md", **extract_options)
print(sorted(os.listdir(".")))
tar.extractall(path="extracted/", **extract_options)
print(sorted(os.listdir("extracted")))

f = tar.extractfile("app.py")
contents = f.read()
print(type(contents))
tar.close()

# Creating new TAR archives
file_list = ["app.py", "config.py", "CONTRIBUTORS.md", "tests.py"]
with tarfile.open("packages.tar", mode="w") as tar:
    for file in file_list:
        tar.add(file)

# Read the contents of the newly created archive
with tarfile.open("packages.tar", mode="r") as t:
    for member in t.getmembers():
        print(member.name)

# Add a file to the existing archive
with tarfile.open("packages.tar", mode="a") as tar:
    tar.add("foo.bar")

with tarfile.open("packages.tar", mode="r") as tar:
    for member in tar.getmembers():
        print(member.name)

# Working with compressed archives
with tarfile.open("packages.tar.gz", mode="w:gz") as tar:
    tar.add("app.py")
    tar.add("config.py")
    tar.add("tests.py")

with tarfile.open("packages.tar.gz", mode="r:gz") as t:
    for member in t.getmembers():
        print(member.name)

# Zstandard compression requires Python 3.14 or later
if sys.version_info >= (3, 14):
    with tarfile.open("packages.tar.zst", mode="w:zst") as tar:
        tar.add("app.py")
    with tarfile.open("packages.tar.zst", mode="r:zst") as t:
        print(t.getnames())
