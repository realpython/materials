from random import shuffle

import nltk

from features import build_features

features = build_features()

# Use 1/4 of the set for training
train_count = len(features) // 4
shuffle(features)
classifier = nltk.NaiveBayesClassifier.train(features[:train_count])
classifier.show_most_informative_features(10)
print(nltk.classify.accuracy(classifier, features[train_count:]))
