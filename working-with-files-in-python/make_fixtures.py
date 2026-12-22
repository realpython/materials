"""Create the sample directories that the tutorial's examples work on.

Run this script first, from inside this folder. Running it again resets
the sample directories to their original state.
"""

import shutil
from pathlib import Path

FIXTURES = {
    "my_directory": [
        "sub_dir/bar.py",
        "sub_dir/foo.py",
        "sub_dir_b/file4.txt",
        "sub_dir_c/config.py",
        "sub_dir_c/file5.txt",
        "file1.py",
        "file2.csv",
        "file3.txt",
    ],
    "some_directory": [
        "sub_dir/file1.py",
        "sub_dir/file2.py",
        "admin.py",
        "data_01_backup.txt",
        "data_01.txt",
        "data_02_backup.txt",
        "data_02.txt",
        "data_03_backup.txt",
        "data_03.txt",
        "tests.py",
    ],
    "walk_directory": [
        "folder_1/file1.py",
        "folder_1/file2.py",
        "folder_1/file3.py",
        "folder_2/file4.py",
        "folder_2/file5.py",
        "folder_2/file6.py",
        "test1.txt",
        "test2.txt",
    ],
    "data": [
        "sub_dir/bar.py",
        "sub_dir/foo.py",
        "file1.py",
        "file2.py",
        "file3.py",
    ],
}


def make_fixtures(base=Path(".")):
    for directory, files in FIXTURES.items():
        root = base / directory
        shutil.rmtree(root, ignore_errors=True)
        for name in files:
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"# {name}\n")
        print(f"Created {root}/")


if __name__ == "__main__":
    make_fixtures()
