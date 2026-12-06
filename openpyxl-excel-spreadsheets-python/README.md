# A Guide to Excel Spreadsheets in Python With openpyxl

This folder contains the sample code and dataset for the Real Python tutorial [A Guide to Excel Spreadsheets in Python With openpyxl](https://realpython.com/openpyxl-excel-spreadsheets-python/).

- `reviews-sample.xlsx`: the sample dataset of Amazon product reviews that the tutorial calls `sample.xlsx`
- `hello_world.py` and `append_data.py`: creating a spreadsheet and appending data to it
- `reading.py`, `iterating.py`, and `products_dict.py`: reading and iterating through the dataset
- `classes.py`, `mapping.py`, and `parse_reviews.py`: converting rows into data classes
- `cells_rows_columns.py` and `managing_sheets.py`: basic spreadsheet operations
- `freeze_and_filter.py`, `formulas.py`, `styles.py`, and `conditional_formatting.py`: freezing panes, filters, formulas, styles, and conditional formatting
- `add_image.py`: adding an image to a spreadsheet
- `bar_chart.py` and `line_chart.py`: adding charts
- `db_classes.py` and `export_classes.py`: exporting data classes to a spreadsheet with a chart
- `pandas_to_excel.py` and `excel_to_pandas.py`: converting between pandas DataFrames and workbooks

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code requires Python 3.11 or later.

## Usage

Run the scripts from this folder. Start with `hello_world.py`, because `append_data.py`, `cells_rows_columns.py`, and `add_image.py` open the `hello_world.xlsx` file it creates:

```sh
(venv) $ python hello_world.py
(venv) $ python append_data.py
(venv) $ python parse_reviews.py
```

Before you run `add_image.py`, save an image as `logo.png` in this folder, as the tutorial describes.

Each script saves its result as a new `.xlsx` file, so you can open it in your spreadsheet editor.
