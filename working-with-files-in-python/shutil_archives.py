import os
import shutil

# Bundle everything in data/ into backup.tar in the current directory
print(shutil.make_archive("backup", "tar", "data/"))

# Extract the archive again
shutil.unpack_archive("backup.tar", "extract_dir/")
print(sorted(os.listdir("extract_dir")))
