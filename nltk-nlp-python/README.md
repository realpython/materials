# Natural Language Processing With Python's NLTK Package

This folder contains the sample code for the Real Python tutorial [Natural Language Processing With Python's NLTK Package](https://realpython.com/nltk-nlp-python/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

NLTK keeps its tokenizers, taggers, and corpora in separate data packages. Download all the packages that the scripts need, including the `book` collection, which is a few hundred megabytes:

```sh
(venv) $ python download_data.py
```

## Usage

Each script covers one section of the tutorial. Run them in the order of the tutorial, or pick the one you're interested in:

```sh
(venv) $ python tokenizing.py
(venv) $ python stop_words.py
(venv) $ python stemming.py
(venv) $ python pos_tagging.py
(venv) $ python lemmatizing.py
(venv) $ python chunking.py
(venv) $ python chinking.py
(venv) $ python named_entities.py
(venv) $ python concordance.py
(venv) $ python dispersion_plots.py
(venv) $ python frequency_distribution.py
(venv) $ python collocations.py
```

The chunking, chinking, and named-entity scripts print their trees to the terminal with `.pretty_print()`. To see the graphical trees from the tutorial, call `.draw()` on a tree instead, which opens a Tkinter window. The plotting scripts open their plots in a Matplotlib window.

## Author

- Joanna Jablonski

## License

Distributed under the MIT license. See `LICENSE` in the root directory of this repository for more information.
