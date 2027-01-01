from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

from data_loading import load_data, split_source

# Bag-of-words model on two example sentences
sentences = ["John likes ice cream", "John hates chocolate."]
vectorizer = CountVectorizer(min_df=1, lowercase=False)
vectorizer.fit(sentences)
print(vectorizer.vocabulary_)
print(vectorizer.transform(sentences).toarray())

# Logistic regression baseline on the Yelp reviews
df = load_data()
sentences_train, sentences_test, y_train, y_test = split_source(df, "yelp")

vectorizer = CountVectorizer()
vectorizer.fit(sentences_train)
X_train = vectorizer.transform(sentences_train)
X_test = vectorizer.transform(sentences_test)
print(repr(X_train))

classifier = LogisticRegression()
classifier.fit(X_train, y_train)
score = classifier.score(X_test, y_test)
print("Accuracy:", score)

# Baseline for each data set
for source in df["source"].unique():
    sentences_train, sentences_test, y_train, y_test = split_source(df, source)

    vectorizer = CountVectorizer()
    vectorizer.fit(sentences_train)
    X_train = vectorizer.transform(sentences_train)
    X_test = vectorizer.transform(sentences_test)

    classifier = LogisticRegression()
    classifier.fit(X_train, y_train)
    score = classifier.score(X_test, y_test)
    print("Accuracy for {} data: {:.4f}".format(source, score))
