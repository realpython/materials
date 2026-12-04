import os
from datetime import datetime, timezone
from os import scandir
from pathlib import Path


def convert_date(timestamp):
    d = datetime.fromtimestamp(timestamp, tz=timezone.utc)
    formatted_date = d.strftime("%d %b %Y")
    return formatted_date


def get_files():
    dir_entries = scandir("my_directory/")
    for entry in dir_entries:
        if entry.is_file():
            info = entry.stat()
            print(
                f"{entry.name}\t Last Modified: {convert_date(info.st_mtime)}"
            )


if __name__ == "__main__":
    print("--- st_mtime with os.scandir() ---")
    with os.scandir("my_directory/") as dir_contents:
        for entry in dir_contents:
            info = entry.stat()
            print(info.st_mtime)

    print("\n--- st_mtime with pathlib ---")
    current_dir = Path("my_directory")
    for path in current_dir.iterdir():
        info = path.stat()
        print(info.st_mtime)

    print("\n--- get_files() ---")
    get_files()
