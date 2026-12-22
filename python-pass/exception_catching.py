import os
import shutil


def ensure_nonexistence(fname):
    try:
        os.remove(fname)
    except FileNotFoundError:
        pass
    except IsADirectoryError:
        shutil.rmtree(fname)


if __name__ == "__main__":
    ensure_nonexistence("does_not_exist.txt")
    print("Nothing to remove, and no error raised")
