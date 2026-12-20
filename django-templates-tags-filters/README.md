# Django Templates: Built-in Tags and Filters

This folder contains the `moviepalace` Django project that you build in the Real Python tutorial [Django Templates: Built-in Tags and Filters](https://realpython.com/django-templates-tags-filters/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run the Django development server:

```console
(venv) $ python manage.py runserver
```

Then visit the views that the tutorial builds:

- `http://127.0.0.1:8000/citizen_kane/`: a template compiled from a string with `Template` and `Context`
- `http://127.0.0.1:8000/casablanca/`: a template loaded from `templates/simple.txt` with `render()`
- `http://127.0.0.1:8000/maltese_falcon/`: template inheritance and inclusion
- `http://127.0.0.1:8000/psycho/`: conditional tags
- `http://127.0.0.1:8000/listing/`: loops, the `{% empty %}` tag, and the `upper`, `length`, and `pluralize` filters
- `http://127.0.0.1:8000/tags/`: the `{% cycle %}`, `{% comment %}`, `{% autoescape %}`, `{% verbatim %}`, `{% url %}`, and `{% now %}` tags, plus `{% get_setting %}` from `django-simple-tags`
- `http://127.0.0.1:8000/filters/`: the string, list, and date and time filters
