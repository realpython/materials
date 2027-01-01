import fputs

print(repr(fputs.__doc__))
print(repr(fputs.__name__))

# Write to an empty file named `write.txt`
print(fputs.fputs("Real Python!", "write.txt"))
with open("write.txt", "r") as f:
    print(f.read())

# Constants
print(fputs.FPUTS_FLAG)
print(fputs.FPUTS_MACRO)

# Custom exception
try:
    fputs.fputs("RP!", "write.txt")
except fputs.StringTooShortError as error:
    print(f"{type(error).__name__}: {error}")

# OSError from a file that can't be opened
try:
    fputs.fputs("Real Python!", "/nonexistent/write.txt")
except OSError as error:
    print(f"{type(error).__name__}: {error}")
