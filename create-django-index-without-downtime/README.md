# How to Create an Index in Django Without Downtime

This folder contains the sample project for the Real Python tutorial [How to Create an Index in Django Without Downtime](https://realpython.com/create-django-index-without-downtime/).

**Note:** The code in this folder has been reformatted with Ruff and might differ slightly in code style from the files that Django generates.

## Setup

The project needs a PostgreSQL server. It has been tested with Python 3.15, Django 6.1, and PostgreSQL 16, and it requires Python 3.12 or later.

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Create a PostgreSQL database and user named `app` with the password `app`, or adjust `DATABASES` in `config/settings.py` to match your server.

## Usage

The project starts in the state right after the initial migration. `app/models.py` already declares the index on `sold_at` in `Meta.indexes`. Apply the initial migration first:

```console
(venv) $ python manage.py migrate app
```

The `stages/` folder holds the final version of the `0002` migration from each section of the tutorial:

- `0002_add_index_runsql.py`: a reversible `RunSQL` migration
- `0002_add_index_separate_database_and_state.py`: a non-atomic `SeparateDatabaseAndState` migration that creates the index concurrently
- `0002_add_index_concurrently.py`: the built-in `AddIndexConcurrently` operation

To try one of them, copy it into `app/migrations/` and apply it:

```console
(venv) $ cp stages/0002_add_index_concurrently.py app/migrations/
(venv) $ python manage.py migrate app
```

Before you try the next one, migrate back to the initial migration and delete the file:

```console
(venv) $ python manage.py migrate app 0001
(venv) $ rm app/migrations/0002_add_index_concurrently.py
```

The `RunSQL` stage creates the index without updating Django's model state, so `python manage.py makemigrations --check` still reports a missing index after you apply it. The tutorial explains why.
