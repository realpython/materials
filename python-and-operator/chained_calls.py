from pathlib import Path

file = Path("hello.txt")
file.touch()

# Use a regular if statement
if file.exists():
    print(file.write_text("Hello!"))
    print(repr(file.read_text()))

# Use an and expression
print(repr(file.exists() and file.write_text("Hello!") and file.read_text()))
