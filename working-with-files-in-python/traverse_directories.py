import os
from pathlib import Path

os.chdir("walk_directory")

print("--- os.walk(), top-down ---")
for dirpath, dirnames, files in os.walk("."):
    print(f"Found directory: {dirpath}")
    for file_name in files:
        print(file_name)

print("\n--- os.walk(), bottom-up ---")
for dirpath, dirnames, files in os.walk(".", topdown=False):
    print(f"Found directory: {dirpath}")
    for file_name in files:
        print(file_name)

print("\n--- Path.walk() ---")
for dirpath, dirnames, files in Path(".").walk():
    print(f"Found directory: {dirpath}")
    for file_name in files:
        print(dirpath / file_name)
