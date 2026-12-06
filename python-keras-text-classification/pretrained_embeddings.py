import keras
from keras import layers
from keras.models import Sequential
import numpy as np

from data_loading import load_data, split_source
from plotting import evaluate, plot_history
from text_vectorization import maxlen, vectorize


def create_embedding_matrix(filepath, vocabulary, embedding_dim):
    word_index = {word: index for index, word in enumerate(vocabulary)}
    embedding_matrix = np.zeros((len(vocabulary), embedding_dim))

    with open(filepath, encoding="utf-8") as f:
        for line in f:
            word, *vector = line.split()
            if word in word_index:
                idx = word_index[word]
                embedding_matrix[idx] = np.array(vector, dtype=np.float32)[
                    :embedding_dim
                ]

    return embedding_matrix


df = load_data()
sentences_train, sentences_test, y_train, y_test = split_source(df, "yelp")
vocab, X_train, X_test = vectorize(sentences_train, sentences_test)
vocab_size = len(vocab)

embedding_dim = 50
embedding_matrix = create_embedding_matrix(
    "data/glove_word_embeddings/glove.6B.50d.txt", vocab, embedding_dim
)
nonzero_elements = np.count_nonzero(np.count_nonzero(embedding_matrix, axis=1))
print(nonzero_elements / vocab_size)

for trainable in (False, True):
    model = Sequential()
    model.add(keras.Input(shape=(maxlen,)))
    model.add(
        layers.Embedding(
            vocab_size,
            embedding_dim,
            embeddings_initializer=keras.initializers.Constant(
                embedding_matrix
            ),
            trainable=trainable,
        )
    )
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
    suffix = "trained" if trainable else "untrained"
    plot_history(history, f"embedding_{suffix}.png")
