from pathlib import Path


def read_file_lbyl(file_path):
    if file_path.exists():
        with file_path.open() as file:
            print(file.read())
    else:
        print("file not found")


def read_file_eafp(file_path):
    try:
        with file_path.open() as file:
            print(file.read())
    except FileNotFoundError:
        print("file not found")


if __name__ == "__main__":
    file_path = Path("/path/to/file.txt")
    read_file_lbyl(file_path)
    read_file_eafp(file_path)
