import fileinput

files = fileinput.input()
for line in files:
    if fileinput.isfirstline():
        print(f"\n--- Reading {fileinput.filename()} ---")
    print(" -> " + line, end="")
print()
