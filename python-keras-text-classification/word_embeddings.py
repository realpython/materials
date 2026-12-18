import keras
from keras import layers
from keras.models import Sequential

from data_loading import load_data, split_source
from plotting import evaluate, plot_history
from text_vectorization import maxlen, vectorize

df = load_data()
sentences_train, sentences_test, y_train, y_test = split_source(df, "yelp")
vocab, X_train, X_test = vectorize(sentences_train, sentences_test)
vocab_size = len(vocab)

embedding_dim = 50

# Embedding layer followed by a Flatten layer
model = Sequential()
model.add(keras.Input(shape=(maxlen,)))
model.add(layers.Embedding(input_dim=vocab_size, output_dim=embedding_dim))
model.add(layers.Flatten())
model.add(layers.Dense(10, activation="relu"))
model.add(layers.Dense(1, activation="sigmoid"))
model.compile(
    optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"]
)
model.summary()

history = model.fit(
    X_train,
    y_train,
    epochs=20,
    verbose=False,
    validation_data=(X_test, y_test),
    batch_size=10,
)
evaluate(model, X_train, y_train, X_test, y_test)
plot_history(history, "embedding_flatten.png")

# Embedding layer followed by a GlobalMaxPooling1D layer
model = Sequential()
model.add(keras.Input(shape=(maxlen,)))
model.add(layers.Embedding(input_dim=vocab_size, output_dim=embedding_dim))
model.add(layers.GlobalMaxPooling1D())
model.add(layers.Dense(10, activation="relu"))
model.add(layers.Dense(1, activation="sigmoid"))
model.compile(
    optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"]
)
model.summary()

history = model.fit(
    X_train,
    y_train,
    epochs=50,
    verbose=False,
    validation_data=(X_test, y_test),
    batch_size=10,
)
evaluate(model, X_train, y_train, X_test, y_test)
plot_history(history, "max_pooling.png")
