# Python and MySQL Database: A Practical Introduction

This folder provides the code examples for the Real Python tutorial [Python and MySQL Database: A Practical Introduction](https://realpython.com/python-mysql/).

The scripts build the tutorial's `online_movie_rating` database, with `movies`, `reviewers`, and `ratings` tables, and then run its queries against it:

- `connect_server.py`: Connects to your MySQL server.
- `create_database.py`: Creates the `online_movie_rating` database and lists the databases on the server.
- `connect_database.py`: Connects to the `online_movie_rating` database.
- `create_tables.py`: Creates the three tables, shows the `movies` schema, and alters the `collection_in_mil` column.
- `insert_records.py`: Inserts the movies, reviewers, and ratings.
- `read_records.py`: Reads records with `SELECT`, `WHERE`, `ORDER BY`, `CONCAT()`, and `.fetchmany()`.
- `join_tables.py`: Finds the highest-rated movies and the most active reviewer with `JOIN` queries.
- `update_records.py`: Updates a reviewer's last name.
- `modify_ratings.py`: Updates a rating from user input with a parameterized query that's safe from SQL injection.
- `delete_records.py`: Shows and then deletes all ratings given by one reviewer.

Every script prompts you for your MySQL username and password.

## Setup

You need a running MySQL server. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code needs Python 3.10 or later. It was tested with Python 3.14, MySQL 8.0, and the versions pinned in `requirements.txt`.

## Usage

Run the scripts in this order, because each one builds on the database state that the previous ones leave behind:

```console
(venv) $ python create_database.py
(venv) $ python create_tables.py
(venv) $ python insert_records.py
(venv) $ python read_records.py
(venv) $ python join_tables.py
(venv) $ python update_records.py
(venv) $ python modify_ratings.py
(venv) $ python delete_records.py
```

To start over, drop the database with `DROP DATABASE online_movie_rating;` in a MySQL shell.
