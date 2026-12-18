# Python and MongoDB: Connecting to NoSQL Databases

The files in this folder provide the code examples discussed in the tutorial [Python and MongoDB: Connecting to NoSQL Databases](https://realpython.com/introduction-to-mongodb-and-python/).

## Setup

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code was tested with Python 3.14 and the versions pinned in `requirements.txt`.

## Usage

Both scripts expect a MongoDB server running on `localhost:27017`. Start the server, then run the examples:

```console
(venv) $ python pymongo_example.py
(venv) $ python mongoengine_example.py
```

The scripts write to the `rptutorials` database.
