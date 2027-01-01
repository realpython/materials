"""Shared feature extraction for the custom and scikit-learn classifiers."""

from statistics import mean

import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

sia = SentimentIntensityAnalyzer()

unwanted = nltk.corpus.stopwords.words("english")
unwanted.extend([w.lower() for w in nltk.corpus.names.words()])


def skip_unwanted(pos_tuple):
    word, tag = pos_tuple
    if not word.isalpha() or word in unwanted:
        return False
    if tag.startswith("NN"):
        return False
    return True


def find_top_100_positive():
    positive_words = [
        word
        for word, tag in filter(
            skip_unwanted,
            nltk.pos_tag(nltk.corpus.movie_reviews.words(categories=["pos"])),
        )
    ]
    negative_words = [
        word
        for word, tag in filter(
            skip_unwanted,
            nltk.pos_tag(nltk.corpus.movie_reviews.words(categories=["neg"])),
        )
    ]

    positive_fd = nltk.FreqDist(positive_words)
    negative_fd = nltk.FreqDist(negative_words)

    common_set = set(positive_fd).intersection(negative_fd)

    for word in common_set:
        del positive_fd[word]
        del negative_fd[word]

    return {word for word, count in positive_fd.most_common(100)}


top_100_positive = find_top_100_positive()


def extract_features(text):
    features = dict()
    wordcount = 0
    compound_scores = list()
    positive_scores = list()

    for sentence in nltk.sent_tokenize(text):
        for word in nltk.word_tokenize(sentence):
            if word.lower() in top_100_positive:
                wordcount += 1
        compound_scores.append(sia.polarity_scores(sentence)["compound"])
        positive_scores.append(sia.polarity_scores(sentence)["pos"])

    # Adding 1 to the final compound score to always have positive numbers
    # since some classifiers you'll use later don't work with negative
    # numbers.
    features["mean_compound"] = mean(compound_scores) + 1
    features["mean_positive"] = mean(positive_scores)
    features["wordcount"] = wordcount

    return features


def build_features():
    features = [
        (extract_features(nltk.corpus.movie_reviews.raw(review)), "pos")
        for review in nltk.corpus.movie_reviews.fileids(categories=["pos"])
    ]
    features.extend(
        [
            (extract_features(nltk.corpus.movie_reviews.raw(review)), "neg")
            for review in nltk.corpus.movie_reviews.fileids(categories=["neg"])
        ]
    )
    return features
