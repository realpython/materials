# Natural Language Processing With spaCy in Python

Corresponding code for the Real Python tutorial [Natural Language Processing With spaCy in Python](https://realpython.com/natural-language-processing-spacy-python/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies, which include the `en_core_web_sm` English model:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

All the examples from the tutorial have been combined into one file, `examples.py`. For the best experience, use VS Code with the [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter). This uses the `# %%` token as a delimiter for separate cells, allowing you to run cells one by one and inspect the output.

Run the cells from the `spacy/` folder so that `examples.py` finds `introduction.txt`. The `displacy.serve()` cells start a local web server at `http://127.0.0.1:5000` and block until you stop it with <kbd>Ctrl</kbd>+<kbd>C</kbd>.
