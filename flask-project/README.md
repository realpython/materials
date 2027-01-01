# Flask Project Structure: Build a Scalable Web App

This folder contains the code for the `board` Flask project that you build in the Real Python tutorial [Flask Project Structure: Build a Scalable Web App](https://realpython.com/flask-project/).

## Setup

Create and activate a virtual environment:

```console
$ python -m venv venv
$ source venv/bin/activate
```

On Windows, activate it with `.\venv\Scripts\activate` instead.

Then, install the dependencies:

```console
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run the Flask development server from this folder, which contains `board/`:

```console
(venv) $ python -m flask --app board run --port 8000 --debug
```

Then, visit `http://localhost:8000` in your browser.
