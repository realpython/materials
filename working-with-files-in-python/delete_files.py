import os
import shutil
from pathlib import Path

# Set up a few files and folders to delete
Path("home").mkdir(exist_ok=True)
Path("home/data.txt").write_text("some data\n")
Path("my_documents/bad_dir").mkdir(parents=True, exist_ok=True)
Path("my_documents/bad_dir/notes.txt").write_text("not empty\n")

data_file = "home/data.txt"

# If the file exists, delete it
if os.path.isfile(data_file):
    os.remove(data_file)
else:
    print(f"Error: {data_file} not a valid filename")

# Use exception handling
try:
    os.remove(data_file)
except OSError as e:
    print(f"Error: {data_file} : {e.strerror}")

data_file = Path("home/data.txt")
try:
    data_file.unlink()
except OSError as e:
    print(f"Error: {data_file} : {e.strerror}")

data_file.unlink(missing_ok=True)

# os.rmdir() and Path.rmdir() only delete empty directories
trash_dir = "my_documents/bad_dir"
try:
    os.rmdir(trash_dir)
except OSError as e:
    print(f"Error: {trash_dir} : {e.strerror}")

trash_dir = Path("my_documents/bad_dir")
try:
    trash_dir.rmdir()
except OSError as e:
    print(f"Error: {trash_dir} : {e.strerror}")

# shutil.rmtree() deletes a whole tree
trash_dir = "my_documents/bad_dir"
try:
    shutil.rmtree(trash_dir)
except OSError as e:
    print(f"Error: {trash_dir} : {e.strerror}")

# Delete empty folders recursively, bottom-up
for dirpath, dirnames, files in os.walk("my_documents", topdown=False):
    try:
        os.rmdir(dirpath)
    except OSError:
        pass

os.rmdir("home")
print("my_documents still exists:", os.path.exists("my_documents"))
