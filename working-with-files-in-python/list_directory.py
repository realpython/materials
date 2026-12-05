import os
from pathlib import Path

basepath = "my_directory/"

print("--- os.listdir() ---")
for entry in os.listdir(basepath):
    print(entry)

print("\n--- os.scandir() ---")
with os.scandir(basepath) as entries:
    for entry in entries:
        print(entry.name)

print("\n--- pathlib.Path.iterdir() ---")
entries = Path(basepath)
for entry in entries.iterdir():
    print(entry.name)

print("\n--- Files only: os.listdir() and os.path ---")
for entry in os.listdir(basepath):
    if os.path.isfile(os.path.join(basepath, entry)):
        print(entry)

print("\n--- Files only: os.scandir() ---")
with os.scandir(basepath) as entries:
    for entry in entries:
        if entry.is_file():
            print(entry.name)

print("\n--- Files only: pathlib ---")
for item in Path(basepath).iterdir():
    if item.is_file():
        print(item.name)

print("\n--- Files only: generator expression ---")
files_in_basepath = (
    entry for entry in Path(basepath).iterdir() if entry.is_file()
)
for item in files_in_basepath:
    print(item.name)

print("\n--- Subdirectories: os.listdir() and os.path ---")
for entry in os.listdir(basepath):
    if os.path.isdir(os.path.join(basepath, entry)):
        print(entry)

print("\n--- Subdirectories: os.scandir() ---")
with os.scandir(basepath) as entries:
    for entry in entries:
        if entry.is_dir():
            print(entry.name)

print("\n--- Subdirectories: pathlib ---")
for entry in Path(basepath).iterdir():
    if entry.is_dir():
        print(entry.name)
