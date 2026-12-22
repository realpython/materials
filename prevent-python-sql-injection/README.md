# Preventing SQL Injection Attacks With Python

This folder provides the code examples for the Real Python tutorial [Preventing SQL Injection Attacks With Python](https://realpython.com/prevent-python-sql-injection/).

## Setup

You need a running PostgreSQL server and Python 3.10 or later.

Create the `psycopgtest` database and its `users` table:

```console
$ createdb -O postgres psycopgtest
$ psql -U postgres -d psycopgtest -f schema.sql
```

Create and activate a virtual environment, then install Psycopg 3:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The scripts connect through `database.py`, which opens a connection to `psycopgtest` on `localhost` as the user `postgres` without a password. Edit that file if your server needs different settings.

## Usage

Run each script from this folder. The scripts match the tutorial's sections:

- `vulnerable_query.py` builds a query with string interpolation and shows how an intruder exploits it. The script restores the `users` table before it exits.
- `query_parameters.py` fixes `is_admin()` with query parameters and uses a `ClientCursor` to show what the escaped query looks like.
- `sql_composition.py` composes queries with `psycopg.sql`. The tutorial's second version of `count_rows()`, which takes a limit, is named `count_rows_with_limit()` here so that both versions fit in one file.

For example:

```console
(venv) $ python query_parameters.py
'haki': False
'ran': True
'foo': False
"' union select true; --": False
SELECT admin FROM users WHERE username = ''' union select true; --'
```

## About the Code

The query in `vulnerable_query.py` is unsafe on purpose. It's there so that you can see an injection attack happen against a local test database. Never build queries like that in a real application.
