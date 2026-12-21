# Django Templates: Implementing Custom Tags and Filters

This folder contains the `dinosoar` Django project that you build in the Real Python tutorial [Django Templates: Implementing Custom Tags and Filters](https://realpython.com/django-template-custom-tags-filters/).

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

Then visit `http://127.0.0.1:8000/show_dino/<name>/`, where `<name>` is one of the templates in `templates/`. Each one demonstrates a custom filter or tag from `dinofacts/templatetags/dinotags.py`:

- `eoraptor`: a page that uses only built-in tags and filters
- `iggy`: the `humanize` filters from `django.contrib.humanize`
- `raptor`: the `first_letters` filter
- `alberto`: the `nth_letters` filter, which takes an argument
- `mosa`: the autoescape-aware `letter_count` filter
- `ptero`: the timezone-aware `bold_time` filter
- `rex`: the `mute` simple tag
- `bronto`: the `make_ul` simple tag
- `apato`: the context-aware `dino_list` simple tag
- `brachio`: the `include_list` inclusion tag, which renders `sublist.html`
- `steg`: the `markdown` block tag, powered by `mistune`
- `tri`: the `shownodes` block tag
