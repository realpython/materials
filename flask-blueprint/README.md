# Use a Flask Blueprint to Architect Your Applications

This folder contains the sample code for the Real Python tutorial [Use a Flask Blueprint to Architect Your Applications](https://realpython.com/flask-blueprint/).

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code was tested with Python 3.15 and Flask 3.1.3. Flask 3.1 requires Python 3.9 or later.

## Usage

Each folder matches a section of the tutorial:

| Folder or file | Tutorial section |
| --- | --- |
| `single_file_app/` | What a Flask Application Looks Like |
| `blueprint_app/` | What a Flask Blueprint Looks Like |
| `nested_blueprints.py` | Nesting Blueprints |
| `ecommerce/` | How to Use Flask Blueprints to Architect Your Application's Code |
| `icons_app/` | Providing Functionality Other Than Views |

Run the single-file and Blueprint apps from inside their folder:

```console
(venv) $ cd blueprint_app
(venv) $ flask run
```

Then open `http://localhost:5000` in your browser.

Run the nested Blueprints example from this folder:

```console
(venv) $ flask --app nested_blueprints run
```

Then open `http://localhost:5000/api/products/`.

Run the e-commerce project from this folder, which contains the `ecommerce/` package:

```console
(venv) $ flask --app ecommerce.app run
```

Then open `http://localhost:5000/products/` for the product list, or `http://localhost:5000/api/products/` for the JSON API. On the first run, the app creates an SQLite database with a few sample products in its `instance/` folder.

Run the icons Blueprint example from inside its folder:

```console
(venv) $ cd icons_app
(venv) $ flask run
```

Then open `http://localhost:5000/icons/add.png`.
