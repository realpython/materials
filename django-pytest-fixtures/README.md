# How to Provide Test Fixtures for Django Models in pytest

This folder contains the sample project for the Real Python tutorial [How to Provide Test Fixtures for Django Models in pytest](https://realpython.com/django-pytest-fixtures/).

**Note:** The code in this folder has been reformatted with Ruff and might differ slightly in code style from the files that Django generates.

## Setup

The project has been tested with Python 3.15, Django 6.1, pytest 9.2, and pytest-django 4.14. It requires Python 3.12 or later and uses the default SQLite database.

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Apply the migrations for Django's built-in apps:

```console
(venv) $ python manage.py migrate
```

## Usage

`test.py` holds the final version of the tests from the tutorial, which use the factory as fixture pattern. Run them with `pytest`:

```console
(venv) $ pytest test.py
```

`group.json` is the Django fixture file from the first part of the tutorial. You can load it from the command line:

```console
(venv) $ python manage.py loaddata group.json
```

The `stages/` folder holds the version of `test.py` at the end of each section of the tutorial:

- `01_django_fixture_in_testcase.py`: a Django `TestCase` that loads `group.json`
- `02_db_fixture.py`: the first pytest test with the `db` fixture
- `03_user_fixture.py`: a `user_A` fixture shared by two tests
- `04_fixture_with_group.py`: the fixture after the `"app_user"` group requirement
- `05_fixture_injection.py`: the `app_user_group` fixture injected into `user_A` and `user_B`
- `06_factory_function.py`: the `create_app_user()` factory function
- `07_factory_as_fixture.py`: the `app_user_factory` fixture, the same as `test.py`

To try one of them, copy it over `test.py` and run the tests. Stage 1 uses Django's test runner, and the other stages use pytest:

```console
(venv) $ cp stages/01_django_fixture_in_testcase.py test.py
(venv) $ python manage.py test test
(venv) $ cp stages/05_fixture_injection.py test.py
(venv) $ pytest test.py
```
