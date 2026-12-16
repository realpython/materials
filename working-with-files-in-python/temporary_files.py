import os
import tempfile
from tempfile import TemporaryFile

# Create a temporary file and write some data to it
fp = TemporaryFile("w+t")
fp.write("Hello universe!")

# Go back to the beginning and read data from file
fp.seek(0)
data = fp.read()
print(data)

# Close the file, after which it will be removed
fp.close()

with TemporaryFile("w+t") as fp:
    fp.write("Hello universe!")
    fp.seek(0)
    print(fp.read())
# File is now closed and removed

with tempfile.TemporaryDirectory() as tmpdir:
    print("Created temporary directory ", tmpdir)
    print(os.path.exists(tmpdir))

# Directory contents have been removed
print(tmpdir)
print(os.path.exists(tmpdir))
