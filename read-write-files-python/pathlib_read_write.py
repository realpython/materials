from pathlib import Path

path = Path("dog_breeds.txt")
content = path.read_text(encoding="utf-8")
print(content.splitlines()[:3])
print(Path("dog_breeds_copy.txt").write_text(content, encoding="utf-8"))
