# Working With Files in Python

This folder provides the code examples for the Real Python tutorial [Working With Files in Python](https://realpython.com/working-with-files-in-python/).

## Setup

You need Python 3.12 or later. Everything in this folder uses the standard library, so there's nothing to install. A few examples need a newer Python, and the scripts skip them on older versions:

- `Path.copy()`, `Path.move()`, and Zstandard-compressed TAR archives need Python 3.14 or later.
- The `parent_mode` argument of `os.makedirs()` needs Python 3.15 or later.

Run the scripts from inside this folder. First, create the sample directories that the examples work on:

```console
$ python make_fixtures.py
Created my_directory/
Created some_directory/
Created walk_directory/
Created data/
```

Run `make_fixtures.py` again at any time to reset the sample directories.

## Usage

Each script covers one section of the tutorial:

| Script | Tutorial section |
|---|---|
| `list_directory.py` | Getting a Directory Listing |
| `file_attributes.py` | Getting File Attributes |
| `make_directories.py` | Making Directories |
| `pattern_matching.py` | Filename Pattern Matching |
| `traverse_directories.py` | Traversing Directories and Processing Files |
| `temporary_files.py` | Making Temporary Files and Directories |
| `delete_files.py` | Deleting Files and Directories |
| `copy_move_rename.py` | Copying, Moving, and Renaming Files and Directories |
| `zip_archives.py` | Reading, Extracting, and Creating ZIP Archives |
| `tar_archives.py` | Opening, Extracting, and Creating TAR Archives |
| `shutil_archives.py` | An Easier Way of Creating Archives |
| `fileinput-example.py` | Reading Multiple Files |

For example:

```console
$ python pattern_matching.py
$ python fileinput-example.py bacon.txt cupcake.txt
```

The scripts that create, delete, or archive files work on their own sample files or in scratch folders (`zip_workspace/`, `tar_workspace/`), so they don't touch anything else on your computer. Directory listings come back in an order that depends on your filesystem, so your output may be sorted differently from the tutorial's.
