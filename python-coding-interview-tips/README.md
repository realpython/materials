# How to Stand Out in a Python Coding Interview

This folder contains sample code for the Real Python tutorial [How to Stand Out in a Python Coding Interview](https://realpython.com/python-coding-interview-tips/).

## Setup

The scripts only use Python's standard library, so there's nothing to install. You need Python 3.7 or later. The code was tested on Python 3.15.

## Usage

Each script matches a section of the tutorial. Run any of them with Python:

```sh
$ python enumerate_fizzbuzz.py
```

| Script | Section |
| --- | --- |
| `enumerate_fizzbuzz.py` | Iterate With `enumerate()` Instead of `range()` |
| `comprehensions_vs_map_filter.py` | Use List Comprehensions Instead of `map()` and `filter()` |
| `debug_with_breakpoint.py` | Debug With `breakpoint()` Instead of `print()` |
| `fstrings.py` | Format Strings With F-Strings |
| `sorting.py` | Sort Complex Lists With `sorted()` |
| `unique_words.py` | Store Unique Values With Sets |
| `generators.py` | Save Memory With Generators |
| `dict_defaults.py` | Define Default Values in Dictionaries With `.get()` and `.setdefault()` |
| `grades_defaultdict.py` | Handle Missing Dictionary Keys With `collections.defaultdict()` |
| `word_counter.py` | Count Hashable Objects With `collections.Counter` |
| `string_constants.py` | Access Common String Groups With `string` Constants |
| `permutations_combinations.py` | Generate Permutations and Combinations With `itertools` |

`debug_with_breakpoint.py` drops you into `pdb`. Type `c` to continue, or run it with `PYTHONBREAKPOINT=0` to skip the breakpoint.
