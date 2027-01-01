# Manage Your To-Do Lists Using Python and Django

Source files supporting the [Manage Your To-Do Lists Using Python and Django](https://realpython.com/django-todo-lists/) step-by-step tutorial on Real Python.

Each `source_code_step_<n>/` folder holds the project as it stands at the end of that step, and `source_code_final/` holds the finished app.

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies from inside the folder that you want to run:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ cd source_code_final/
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Create the database and start the development server:

```console
(venv) $ python manage.py migrate
(venv) $ python manage.py runserver
```

Then open `http://localhost:8000/` in your browser. The `source_code_step_1/` folder only contains the requirements file, because you create the Django project in step 2.
