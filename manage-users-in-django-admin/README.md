# What You Need to Know to Manage Users in Django Admin

This folder contains the sample code for the Real Python tutorial [What You Need to Know to Manage Users in Django Admin](https://realpython.com/manage-users-in-django-admin/).

The Django project puts every technique from the tutorial together:

- `users/admin.py`: the custom `User` admin with a read-only `date_joined` field, fields that only superusers can change, a guard against staff users editing their own permissions, and the `activate_users` action restricted to users with the change permission. `NoDeleteUserAdmin` is the example from the "Override Permissions" section.
- `users/views.py` and `users/templates/users/user_list.html`: enforcing permissions in views and templates
- `users/tests.py`: tests that check each rule
- `check_permissions.py`: the permission checks from the Django shell examples as a script

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Apply the migrations and create a superuser:

```sh
(venv) $ python manage.py migrate
(venv) $ python manage.py createsuperuser
```

## Usage

Run the tests to see every rule in action:

```sh
(venv) $ python manage.py test
```

Run the permission checks:

```sh
(venv) $ python check_permissions.py
False
True
```

Start the development server and log in to the admin at `http://127.0.0.1:8000/admin/auth/user/`:

```sh
(venv) $ python manage.py runserver
```

To see the restrictions, create a staff user with permissions on the `User` model and log in as that user.
