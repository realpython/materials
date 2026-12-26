# How to Write an Installable Django App

This folder holds the sample code for the Real Python tutorial [How to Write an Installable Django App](https://realpython.com/installable-django-app/).

It mirrors the repository of the `realpython-django-receipts` package that the tutorial builds:

- `000_before/` is the `receipts` app while it still lives inside the `sample_project` Django project.
- The top level is the same app after you've moved it into `src/` and packaged it with `pyproject.toml`. The `sample_project/` directory keeps the project around for manual testing, and the `boot_django.py`, `load_tests.py`, `makemigrations.py`, `migrate.py`, and `djangoshell.py` scripts run Django against the app without a project.

## Setup

You need Python 3.11 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install django==6.1.4
(venv) $ python -m pip install -e ".[dev]"
```

The second command installs the `receipts` app in editable mode together with the pinned development tools (`build==1.6.1`, `nox==2026.12.24`, and `twine==7.0.0`). The package itself requires `Django>=5.2`, which is the oldest Django series the tutorial tests against.

## Usage

Run the app's tests without a project:

```console
(venv) $ python load_tests.py
```

Pass a test label to run a single test:

```console
(venv) $ python load_tests.py receipts.tests.ReceiptTest.test_receipt
```

Test every supported combination of Python and Django. This needs the interpreters for Python 3.11 through 3.15 on your `PATH`, for example through `pyenv`:

```console
(venv) $ nox
```

Build the distributions that you'd upload to PyPI:

```console
(venv) $ python -m build
```

To try the app inside the sample project, install the project's requirements, which point back at this folder, and run the development server:

```console
(venv) $ cd sample_project/
(venv) $ python -m pip install -r requirements.txt
(venv) $ python manage.py migrate
(venv) $ python manage.py createsuperuser
(venv) $ python manage.py runserver
```

Then add some receipts in the Django admin at `http://127.0.0.1:8000/admin/` and view them at `http://127.0.0.1:8000/receipts/receipt_json/`.

The `000_before/` project works the same way after `python -m pip install -r 000_before/requirements.txt`, except that the `receipts` app is already part of the project.
