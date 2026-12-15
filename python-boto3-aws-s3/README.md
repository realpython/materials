# Python, Boto3, and AWS S3: Demystified

This folder contains the sample code for the Real Python tutorial [Python, Boto3, and AWS S3: Demystified](https://realpython.com/python-boto3-aws-s3/).

## Setup

You need Python 3.10 or later and an AWS account. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Boto3 reads your credentials from `~/.aws/credentials` and your default region from `~/.aws/config`. The tutorial's *Installation* section shows how to create an IAM user with an access key and fill in both files.

## Usage

- `helpers.py` contains the helper functions that you write throughout the tutorial, such as `create_bucket()`, `create_temp_file()`, and `delete_all_objects()`.
- `s3_tutorial.py` runs every step of the tutorial in order: it creates two buckets, uploads, downloads, copies, and deletes objects, sets an ACL, encryption, a storage class, and versioning, traverses your buckets and objects, and then deletes everything it created.

Run the walkthrough from this folder:

```console
(venv) $ python s3_tutorial.py
```

The script talks to your real AWS account. The buckets and objects only exist while it runs, but S3 bills you for the requests it makes. The script also writes three small text files into your current working directory.

The ACL step re-enables ACLs and removes the public access block on the first bucket, as the tutorial does. Treat this as a practice setup and don't apply it to buckets that you use for real data.
