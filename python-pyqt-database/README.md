# Handling SQL Databases With PyQt: The Basics

This folder provides the code examples for the Real Python tutorial [Handling SQL Databases With PyQt: The Basics](https://realpython.com/python-pyqt-database/).

## Setup

You need Python 3.8 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run `queries.py` first. It creates the `contacts.sqlite` database in your current directory and populates it with sample data:

```console
(venv) $ python queries.py
['contacts', 'sqlite_sequence']
```

The other scripts are standalone PyQt5 applications:

- `connection_error.py`: handles a failed database connection with a `QMessageBox`
- `qtablewidget_app.py`: displays the `contacts` table in a `QTableWidget`
- `qtableview_app.py`: displays and edits the `contacts` table with `QTableView` and `QSqlTableModel`

Run the two table apps from the folder that holds `contacts.sqlite`:

```console
(venv) $ python qtableview_app.py
```
