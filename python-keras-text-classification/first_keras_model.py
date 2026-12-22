import keras
from keras import layers
from keras.models import Sequential
from sklearn.feature_extraction.text import CountVectorizer

from data_loading import load_data, split_source
from plotting import evaluate, plot_history

df = load_data()
sentences_train, sentences_test, y_train, y_test = split_source(df, "yelp")

vectorizer = CountVectorizer()
vectorizer.fit(sentences_train)
X_train = vectorizer.transform(sentences_train)
X_test = vectorizer.transform(sentences_test)

input_dim = X_train.shape[1]  # Number of features

model = Sequential()
model.add(keras.Input(shape=(input_dim,)))
model.add(layers.Dense(10, activation="relu"))
model.add(layers.Dense(1, activation="sigmoid"))
model.compile(
    loss="binary_crossentropy", optimizer="adam", metrics=["accuracy"]
)
model.summary()

history = model.fit(
    X_train,
    y_train,
    epochs=100,
    verbose=False,
    validation_data=(X_test, y_test),
    batch_size=10,
)
evaluate(model, X_train, y_train, X_test, y_test)
plot_history(history, "first_model.png")
