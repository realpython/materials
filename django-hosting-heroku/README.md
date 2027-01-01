# Hosting a Django Project on Heroku

This is a companion project to a Real Python tutorial about [hosting a Django project on Heroku](https://realpython.com/django-hosting-on-heroku/). It's a bare-bones Django project without any views, configured for Heroku with Gunicorn, WhiteNoise, dj-database-url, and psycopg.

You'll need Python 3.12 or later, Git, and the [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli). The project pins Python 3.15 for Heroku in its `.python-version` file.

## Instructions

You should follow the step-by-step instructions in the tutorial to deploy this project to Heroku. Alternatively, you can run the finished project by following the instructions below.

Download the code by cloning the `materials` repository:

```shell
$ git clone https://github.com/realpython/materials.git
```

Create a new local Git repository:

```shell
$ cd materials/django-hosting-heroku/source_code_final/portfolio-project
$ git init
$ git add .
$ git commit -m "Initial commit"
```

Deploy the code to Heroku:

```shell
$ heroku login
$ heroku create
$ heroku addons:create heroku-postgresql:essential-0
$ heroku config:set SECRET_KEY=$(head -c 32 /dev/urandom | base64)
$ git push heroku master
$ heroku open
```

Optionally, for local development:

```shell
$ python3 -m venv ./venv --prompt portfolio
$ source venv/bin/activate
(portfolio) $ python -m pip install -r requirements.txt
(portfolio) $ python -m pip install --upgrade pip
(portfolio) $ heroku config --shell > .env
(portfolio) $ heroku local
```

Navigate your web browser to <http://0.0.0.0:5006/>
