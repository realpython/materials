# pandas: How to Read and Write Files

This folder provides the code examples for the Real Python tutorial [pandas: How to Read and Write Files](https://realpython.com/pandas-read-write-files/).

## Setup

You'll need Python 3.11 or later. Consider creating a [Python virtual environment](https://realpython.com/python-virtual-environments-a-primer/) before installing the dependencies:

```console
$ python3 -m venv .venv/ --prompt pandas-read-write-files
$ source .venv/bin/activate
(pandas-read-write-files) $ python -m pip install -r requirements.txt
```

## Usage

Run the scripts from inside this folder, since they import the shared example data from `countries.py`:

```console
(pandas-read-write-files) $ python csv_files.py
```

Each script holds the code from one part of the tutorial. The examples that the tutorial shows at the interactive prompt are `print()` calls here, in the same order as the article:

| File | Tutorial section |
| --- | --- |
| `csv_files.py` | Using the pandas `read_csv()` and `.to_csv()` Functions, CSV Files |
| `excel_files.py` | Using pandas to Write and Read Excel Files, Excel Files |
| `json_files.py` | JSON Files |
| `html_files.py` | HTML Files |
| `sql_files.py` | SQL Files |
| `pickle_files.py` | Pickle Files |
| `big_data.py` | Working With Big Data |

The module `countries.py` holds the nested dictionary with the data about twenty countries, plus `create_countries()`, which rebuilds the `DataFrame` from the "Preparing Data" section.

The scripts write their files, such as `data.csv`, `data.xlsx`, and `data.db`, to this folder. Run `sql_files.py` before `big_data.py`, because the `read_sql()` example in `big_data.py` reads the `data.db` database.
