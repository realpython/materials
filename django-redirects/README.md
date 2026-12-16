# The Ultimate Guide to Django Redirects

This folder contains the sample code for the Real Python tutorial [The Ultimate Guide to Django Redirects](https://realpython.com/django-redirects/).

The Django project wires every redirect example from the tutorial into a URL, so you can try each one in your browser or with `curl`:

- `shop/views.py`: the `redirect()` shortcut, the `HttpResponseRedirect` class, `RedirectView`, and the contact form that redirects after a `POST`
- `shop/query_strings.py`: passing parameters with redirects
- `shop/responses.py`: a custom response class for status code `307`
- `shop/refactoring.py` and `shop/loops.py`: the pitfalls, including a redirect that never happens and a redirect loop
- `shop/tests.py`: tests that check where each URL redirects to
- `url_safety.py` and `response_classes.py`: the Python shell examples as scripts

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Apply the migrations:

```sh
(venv) $ python manage.py migrate
```

## Usage

Run the tests to see every redirect in action:

```sh
(venv) $ python manage.py test
```

Start the development server:

```sh
(venv) $ python manage.py runserver
```

Then follow a redirect with `curl`, for example:

```sh
$ curl -i http://127.0.0.1:8000/redirect/
$ curl -i http://127.0.0.1:8000/search/kittens/
$ curl -i http://127.0.0.1:8000/some-view/
```

Run the standalone scripts:

```sh
(venv) $ python url_safety.py
(venv) $ python response_classes.py
```
