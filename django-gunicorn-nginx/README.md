# Securely Deploy a Django App With Gunicorn, Nginx, & HTTPS

This directory contains the Django project created in the tutorial [Securely Deploy a Django App With Gunicorn, Nginx, & HTTPS](https://realpython.com/django-nginx-gunicorn/).

It requires Python 3.12 or higher and was tested with Python 3.14, Django 6.1.4, Gunicorn 27.0.1, and Nginx 1.28 on Ubuntu Server 26.04 LTS.

Here's what this repository and the tutorial illustrate:

- How you can take your Django app **from development to production**
- How you can **host your app** on a real-world public domain
- How to introduce **Gunicorn** and **Nginx** into the request and response chain
- How **HTTP headers** can fortify your site's HTTPS security

## Setup

Install the pinned requirements and migrate your database:

```bash
python3 -m venv env
source env/bin/activate
python3 -m pip install -r requirements/prod.txt
echo "export SECRET_KEY='$(openssl rand -hex 40)'" > .DJANGO_SECRET_KEY
source .DJANGO_SECRET_KEY
python3 manage.py migrate
python3 manage.py check
```

For the HTTPie client that the tutorial uses to inspect responses, also install `requirements/dev.txt`.

## Usage

The Gunicorn configuration files live in `config/gunicorn/`, and the final Nginx site configuration lives in `config/etc/nginx/sites-available/supersecure`. Replace `supersecure.codes` with your own domain, then follow the tutorial to run the app behind Gunicorn and Nginx:

```bash
gunicorn -c config/gunicorn/dev.py
```

The tutorial's HTTPS, HSTS, `Referrer-Policy`, and `Content-Security-Policy` steps rely on Django 6.0's built-in CSP middleware and on a Let's Encrypt certificate installed with Certbot.
