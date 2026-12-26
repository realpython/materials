# Deploying a Python Flask Example Application Using Heroku

Source files supporting the [Deploying a Python Flask Example Application Using Heroku](https://realpython.com/flask-by-example-part-1-project-setup/) article on [Real Python](https://realpython.com/).

## Setup

You'll need Python 3.10 or later. The tutorial was tested with Python 3.15, which is also the version that `.python-version` asks Heroku to install.

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python3 -m venv venv
$ source venv/bin/activate
(venv) $ python3 -m pip install -r requirements.txt
```

## Usage

Run the app locally with Flask's development server:

```console
(venv) $ SECRET_KEY=key-read-from-env-var flask run --debug
```

Then open `http://localhost:5000` in your browser.

To deploy to Heroku, follow the tutorial. The `Procfile` tells Heroku to serve the app with Gunicorn, and `.python-version` pins the Python version.
