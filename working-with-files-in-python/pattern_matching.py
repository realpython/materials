import fnmatch
import glob
import os
from pathlib import Path

print("--- .endswith() ---")
for f_name in os.listdir("some_directory"):
    if f_name.endswith(".txt"):
        print(f_name)

print("\n--- fnmatch: *.txt ---")
for file_name in os.listdir("some_directory/"):
    if fnmatch.fnmatch(file_name, "*.txt"):
        print(file_name)

print("\n--- fnmatch: data_*_backup.txt ---")
for filename in os.listdir("some_directory/"):
    if fnmatch.fnmatch(filename, "data_*_backup.txt"):
        print(filename)

print("\n--- glob.glob() ---")
print(glob.glob("*.py", root_dir="some_directory"))

for name in glob.glob("*[0-9]*.txt", root_dir="some_directory"):
    print(name)

print("\n--- glob.iglob(), recursive ---")
root = "some_directory"
for file in glob.iglob("**/*.py", recursive=True, root_dir=root):
    print(file)

print("\n--- Path.glob() ---")
p = Path("some_directory")
for name in p.glob("*.p*"):
    print(name)
