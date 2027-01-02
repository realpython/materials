from collections import deque

recent_files = deque(["core.py", "README.md", "__init__.py"], maxlen=3)

recent_files.appendleft("database.py")
print(recent_files)

recent_files.appendleft("requirements.txt")
print(recent_files)
