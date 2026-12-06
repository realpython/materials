import os
import shutil
import zipfile
from pathlib import Path

# Work inside a scratch folder so that the extracted files don't mix with
# the scripts. The archive is built from the data/ folder that
# make_fixtures.py creates.
shutil.rmtree("zip_workspace", ignore_errors=True)
os.mkdir("zip_workspace")
shutil.make_archive("zip_workspace/data", "zip", "data/")
os.chdir("zip_workspace")

# Reading ZIP files
with zipfile.ZipFile("data.zip", "r") as zipobj:
    print(zipobj.namelist())

with zipfile.ZipFile("data.zip", "r") as zipobj:
    bar_info = zipobj.getinfo("sub_dir/bar.py")
    print(bar_info.file_size)

print(bar_info.date_time)
print(bar_info.compress_size)
print(bar_info.filename)

# Extracting ZIP archives
print(os.listdir("."))
data_zip = zipfile.ZipFile("data.zip", "r")

# Extract a single file to current directory
print(data_zip.extract("file1.py"))
print(os.listdir("."))

# Extract all files into a different directory
data_zip.extractall(path="extract_dir/")
print(os.listdir("."))
print(os.listdir("extract_dir"))
data_zip.close()

# Extracting data from password protected archives works like this, given
# an encrypted secret.zip. The password must be a bytes object:
#
# with zipfile.ZipFile("secret.zip", "r") as pwd_zip:
#     pwd_zip.extractall(path="extract_dir", pwd=b"Quish3@o")

# Creating new ZIP archives
os.chdir("extract_dir")
file_list = ["file1.py", "sub_dir/", "sub_dir/bar.py", "sub_dir/foo.py"]
with zipfile.ZipFile("new.zip", "w") as new_zip:
    for name in file_list:
        new_zip.write(name)

# Open a ZipFile object in append mode
Path("data.txt").write_text("some data\n")
Path("latin.txt").write_text("Lorem ipsum dolor sit amet.\n")
with zipfile.ZipFile("new.zip", "a") as new_zip:
    new_zip.write("data.txt")
    new_zip.write("latin.txt")

with zipfile.ZipFile("new.zip", "r") as new_zip:
    print(new_zip.namelist())
