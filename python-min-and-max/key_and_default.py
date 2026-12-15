print(repr(min(["20", "3", "35", "7"])))
print(repr(max(["20", "3", "35", "7"])))

print(repr(min(["20", "3", "35", "7"], key=int)))
print(repr(max(["20", "3", "35", "7"], key=int)))

print(min([], default=42))
print(max([], default=42))
