# Customize the Django Admin With Python

This folder contains the sample code for the Real Python tutorial [Customize the Django Admin With Python](https://realpython.com/customize-django-admin-python/).

The `School` project holds the finished state of the tutorial:

- `School/core/models.py`: the `Person`, `Course`, and `Grade` models with their `.__str__()` methods
- `School/core/admin.py`: the customized `PersonAdmin` and `CourseAdmin` classes, including `list_display`, `list_filter`, `search_fields`, `fields`, `.get_form()`, and the `PersonAdminForm` validation
- `School/core/fixtures/school.json`: the sample students, courses, and grades
- `School/templates/registration/logged_out.html`: the overridden logout template

The code was tested with Python 3.15 and Django 6.1.4. Django 6.1 requires Python 3.12 or later.

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Change into the project directory, apply the migrations, create a superuser, and load the sample data:

```sh
(venv) $ cd School
(venv) $ python manage.py migrate
(venv) $ python manage.py createsuperuser
(venv) $ python manage.py loaddata school
```

## Usage

Start the development server:

```sh
(venv) $ python manage.py runserver
```

Then visit `http://127.0.0.1:8000/admin/` and log in with the superuser credentials you created. The *People* and *Courses* change lists show the customized columns, filters, and search box. Click *LOG OUT* to see the overridden logout page.
