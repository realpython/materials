# Python and TOML: Read, Write, and Configure With tomllib

This folder contains the sample code for the Real Python tutorial [Python and TOML: Read, Write, and Configure With `tomllib`](https://realpython.com/python-toml/).

The scripts follow the tutorial section by section:

- `validate_config.py`: checking the structure of a configuration with structural pattern matching
- `read_toml.py`: reading TOML from files and strings with `tomli`
- `read_toml_compat.py`: using `tomllib` when it's available and `tomli` otherwise
- `julian_date.py`: parsing high-precision numbers with `Decimal`
- `config/` and `use_config.py`: wrapping a configuration file in a package
- `to_toml.py`: a basic, handwritten TOML writer
- `write_toml.py`: writing TOML with `to_toml.py` and with `tomli_w`
- `round_trip.py`: comparing how `tomli_w` and `tomlkit` preserve style
- `create_toml.py`: creating a TOML document from scratch with `tomlkit`
- `inspect_toml.py`: exploring the data types in `tomlkit`
- `update_toml.py`: updating an existing TOML document with `tomlkit`

The scripts read their example data from `tic_tac_toe.toml` and `tic-tac-toe-config.toml`.

## Setup

You need Python 3.10 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

If you're using Python 3.11 or later, then you can replace `tomli` with `tomllib` from the standard library in any of the scripts.

## Usage

Run any of the scripts from this folder, for example:

```console
(venv) $ python read_toml.py
```

Two of the scripts also create a file in the current directory: `write_toml.py` creates `dumped_config.toml`, and `update_toml.py` creates `updated_config.toml`.
