# Reading and Writing Files in Python

This folder provides the code examples for the Real Python tutorial [Reading and Writing Files in Python (Guide)](https://realpython.com/read-write-files-python/).

## Setup

The examples only use Python's standard library, so there's nothing to install. You need Python 3.6 or later. On Python 3.14 and older, the default text encoding depends on your operating system's locale, so the output of some examples may differ on Windows.

## Usage

The scripts read and write their files in the current working directory, so run them from inside this folder:

```shell
$ python reading_files.py
```

Each script holds the code from one section of the tutorial. The examples that the tutorial shows at the interactive prompt are included as `print()` calls, in the same order as the article:

| File | Tutorial section |
| --- | --- |
| `character_encodings.py` | Character Encodings |
| `file_objects.py` | Opening and Closing a File in Python |
| `reading_files.py` | Reading and Writing Opened Files, Iterating Over Each Line in the File |
| `writing_files.py` | Reading and Writing Opened Files (writing) |
| `working_with_bytes.py` | Working With Bytes |
| `create_dos_file.py`, `dos2unix.py`, `compare_line_endings.py` | A Full Example: `dos2unix.py` |
| `project/` | Locating Your Script With `__file__` |
| `appending.py` | Appending to a File |
| `two_files.py` | Working With Two Files at the Same Time |
| `pathlib_read_write.py` | Reading and Writing Files With `pathlib` |
| `my_file_reader.py`, `png_reader.py`, `read_png_chunks.py` | Creating Your Own Context Manager |

To try the `dos2unix` tool, create a file with Windows line endings first, convert it, and then compare the raw bytes:

```shell
$ python create_dos_file.py
$ python dos2unix.py dog_breeds_dos.txt
$ python compare_line_endings.py
```

To see `__file__` in action, run `main.py` from the `project/` folder:

```shell
$ cd project/
$ python main.py
```

There are also two data files:

| File | Description |
| --- | --- |
| `dog_breeds.txt` | The ten dog breeds that the tutorial reads and writes |
| `jack_russell.png` | The Jack Russell Terrier picture from the tutorial, used by the binary examples |

`appending.py` adds `Beagle` to `dog_breeds.txt`, just like the tutorial does before the `pathlib` section. Restore the file afterward if you want to run the other examples again with the original ten breeds. The other scripts create new files such as `dog_breeds_reversed.txt` and `dog_breeds_copy.txt`, which aren't checked in.

The photo of the Jack Russell Terrier is from [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Jack_Russell_Terrier_1.jpg) and is licensed under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
