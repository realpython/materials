import os
import shutil
import sys
from pathlib import Path

# Start from a clean slate so that the script can run more than once.
for name in ["path", "data_1", "data1_backup", "dir_1", "backup", "data_2"]:
    shutil.rmtree(name, ignore_errors=True)
for name in ["first.zip", "first_01.zip", "data_01.txt", "data.txt"]:
    Path(name).unlink(missing_ok=True)

Path("path/to/dest_dir").mkdir(parents=True)
Path("path/to/file.txt").write_text("some data\n")
Path("data_1").mkdir()
Path("data_1/notes.txt").write_text("some notes\n")
Path("dir_1").mkdir()
Path("first.zip").touch()
Path("data_01.txt").touch()

# Copying files
src = "path/to/file.txt"
dst = "path/to/dest_dir"
print(shutil.copy(src, dst))
print(shutil.copy2(src, dst))

# Copying directories
print(repr(shutil.copytree("data_1", "data1_backup")))

# Moving files and directories
print(repr(shutil.move("dir_1/", "backup/")))

# Renaming files and directories
os.rename("first.zip", "first_01.zip")
data_file = Path("data_01.txt")
print(repr(data_file.rename("data.txt")))

# Copying and moving with pathlib requires Python 3.14 or later
if sys.version_info >= (3, 14):
    print(repr(Path("data_1").copy("data_2")))
    print(repr(Path("data_2").move("backup/data_2")))

# Clean up
for name in ["path", "data_1", "data1_backup", "backup"]:
    shutil.rmtree(name)
for name in ["first_01.zip", "data.txt"]:
    os.remove(name)
