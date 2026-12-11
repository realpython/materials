# Sentiment Analysis: First Steps With Python's NLTK Library

This folder contains the sample code for the Real Python tutorial [Sentiment Analysis: First Steps With Python's NLTK Library](https://realpython.com/python-nltk-sentiment-analysis/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

NLTK keeps its corpora, taggers, and tokenizers in separate data packages. Download the ones that the scripts need:

```sh
(venv) $ python download_data.py
```

## Usage

Each script covers one section of the tutorial. Run them in the order of the tutorial, or pick the one you're interested in:

```sh
(venv) $ python compiling_data.py
(venv) $ python frequency_distributions.py
(venv) $ python concordance_collocations.py
(venv) $ python vader_tweets.py
(venv) $ python vader_movie_reviews.py
(venv) $ python bigram_finders.py
(venv) $ python naive_bayes_classifier.py
(venv) $ python sklearn_classifiers.py
```

The two classifier scripts share the feature extraction in `features.py`. Building the features tags and scores all two thousand movie reviews, so expect these scripts to take a few minutes. The scripts shuffle the data, so your accuracy numbers will vary slightly from run to run.

## Author

- Marius Mogyorosi

## License

Distributed under the MIT license. See `LICENSE` in the root directory of this repository for more information.
