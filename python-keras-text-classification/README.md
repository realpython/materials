# Practical Text Classification With Python and Keras

This folder contains the sample code for the Real Python tutorial [Practical Text Classification With Python and Keras](https://realpython.com/python-keras-text-classification/).

## Setup

The code was tested with Python 3.14. TensorFlow doesn't publish wheels for Python 3.15 yet, so use Python 3.14 or older.

Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Download the [Sentiment Labelled Sentences](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences) data set from the UCI Machine Learning Repository. Unzip it, rename the extracted `sentiment labelled sentences` folder to `sentiment_analysis`, and move it into a `data/` folder next to the scripts.

For `pretrained_embeddings.py`, you also need the [GloVe](https://nlp.stanford.edu/projects/glove/) word embeddings. Download `glove.6B.zip` (822 MB) and extract `glove.6B.50d.txt` into `data/glove_word_embeddings/`.

The resulting layout looks like this:

```
data/
├── glove_word_embeddings/
│   └── glove.6B.50d.txt
└── sentiment_analysis/
    ├── amazon_cells_labelled.txt
    ├── imdb_labelled.txt
    └── yelp_labelled.txt
```

## Usage

Run the scripts in the order of the tutorial's sections:

```sh
(venv) $ python data_loading.py
(venv) $ python baseline_model.py
(venv) $ python first_keras_model.py
(venv) $ python one_hot_encoding.py
(venv) $ python text_vectorization.py
(venv) $ python word_embeddings.py
(venv) $ python pretrained_embeddings.py
(venv) $ python convolutional_model.py
(venv) $ python random_search.py
```

The training scripts print the training and testing accuracy and save the training history plots as PNG files in the current folder. Because the weights start out random, your numbers will differ a little from the ones in the tutorial. If the Flatten model in `word_embeddings.py` gets stuck at a training accuracy of about 0.5067, then it predicts the same label for every review. Run the script again.

`random_search.py` runs a cross-validated random search over all three data sets, which takes roughly ten minutes on a laptop without a GPU. It appends its results to `data/output.txt`.
