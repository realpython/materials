# GitHub Copilot: Fly With Python at the Speed of Thought

Supplementing materials for the [tutorial on GitHub Copilot](https://realpython.com/github-copilot-python/) hosted on Real Python.

The cheat sheet with the keyboard shortcuts is in `GitHub Copilot (Keyboard Shortcuts).pdf`. The Python files contain the code that GitHub Copilot generates in the tutorial. Your own suggestions may look different.

## Setup

You need Python 3.10 or later. Create and activate a virtual environment, then install the dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

On Windows, activate the virtual environment with `venv\Scripts\activate` instead.

## Usage

| File                                    | Section in the tutorial                                 |
|-----------------------------------------|---------------------------------------------------------|
| `greetings.py`                          | Use a Python Comment to Describe the Problem            |
| `offensive_words.py`                    | Add More Comments to Increase the Problem Complexity    |
| `sonar_sweep.py`                        | Solve a Programming Contest Puzzle                      |
| `find_roots.py`                         | Let GitHub Copilot Read Your Mind                       |
| `find_complex_roots.py`                 | Provide Context to Get Better Suggestions               |
| `person.py`                             | Benefit From GitHub Copilot's Creativity                |
| `sql_query.py`                          | Become a Programming Polyglot With a Personal Translator |
| `employees.py`                          | Generate Sample Data Fixtures for Testing               |
| `test_person.py`                        | Wish for a Test Case to Magically Appear                |
| `hashtable.py`, `test_hashtable.py`     | Exercise Test-Driven Development (TDD)                  |
| `save_json.py`                          | Never Think About Boilerplate Code Again                |
| `github_api_client.py`                  | Always Have the API Documentation at Your Fingertips    |
| `custom_api.py`, `main.py`              | Teach GitHub Copilot to Speak Your Own Dialect          |
| `books_api.py`, `books.sql`             | Navigate an Unfamiliar Framework or Library             |

Run a script by passing its name to Python:

```console
(venv) $ python find_complex_roots.py
```

Run the tests with pytest:

```console
(venv) $ python -m pytest
```

To call the GitHub API, set the `GITHUB_API_TOKEN` environment variable to your personal access token first, and then start the client in interactive mode:

```console
(venv) $ python -i github_api_client.py
>>> get_repository_names("gvanrossum")
```

On Linux, `main.py` needs the `spd-say` command, which is part of Speech Dispatcher.

To run the Flask application, create the `books.db` database, start the server, and then visit <http://127.0.0.1:5000/books>:

```console
(venv) $ sqlite3 books.db < books.sql
(venv) $ python books_api.py
```
