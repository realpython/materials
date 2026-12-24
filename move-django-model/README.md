# How to Move a Django Model to Another App

This folder contains the sample projects for the Real Python tutorial [How to Move a Django Model to Another App](https://realpython.com/move-django-model/).

**Note:** The Python files in this folder have been reformatted with Ruff, so they might differ slightly in code style from the files that Django generates. The migration files are kept as Django generated them, with the edits that the tutorial walks you through.

## Setup

The projects need a PostgreSQL server. They have been tested with Python 3.15, Django 6.1, and PostgreSQL 16, and they require Python 3.12 or later.

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Create a PostgreSQL database and user named `store` with the password `store`, or adjust `DATABASES` in the `store/settings.py` file of each project to match your server.

## Usage

Each subfolder is a complete Django project in the state that the corresponding part of the tutorial leaves it in:

- `initial/`: The starting point, with the `Product` model in the `catalog` app and a `Sale` model in the `sale` app
- `copy_data/`: The Long Way, which copies the data into a new `product_product` table with a `RunSQL` data migration
- `reference_table/`: The Short Way, which points the new model at the old table with `db_table` and `SeparateDatabaseAndState`
- `rename_table/`: The Django Way, which renames the old table with `AlterModelTable`

Every approach starts from the same initial state. To reproduce the tutorial, apply the initial migrations and create the sample data first:

```console
(venv) $ cd initial/
(venv) $ python manage.py migrate
(venv) $ python manage.py shell
```

```pycon
>>> from catalog.models import Category, Product
>>> clothes = Category.objects.create(name="Clothes")
>>> shoes = Category.objects.create(name="Shoes")
>>> Product.objects.create(name="Pants", category=clothes)
>>> Product.objects.create(name="Shirt", category=clothes)
>>> Product.objects.create(name="Boots", category=shoes)
```

Then, switch to one of the other projects and apply its migrations against the same database. The initial migrations are identical in every project, so Django only applies the migrations that move the model:

```console
(venv) $ cd ../rename_table/
(venv) $ python manage.py migrate
(venv) $ python manage.py sqlmigrate catalog 0003
```

Before you try another approach, drop and re-create the database, then start again from `initial/`.
