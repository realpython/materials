import keras
from keras import layers
from keras.models import Sequential
from scikeras.wrappers import KerasClassifier
from sklearn.model_selection import RandomizedSearchCV, train_test_split

from data_loading import load_data
from text_vectorization import vectorize


def create_model(num_filters, kernel_size, vocab_size, embedding_dim, maxlen):
    model = Sequential()
    model.add(keras.Input(shape=(maxlen,)))
    model.add(layers.Embedding(vocab_size, embedding_dim))
    model.add(layers.Conv1D(num_filters, kernel_size, activation="relu"))
    model.add(layers.GlobalMaxPooling1D())
    model.add(layers.Dense(10, activation="relu"))
    model.add(layers.Dense(1, activation="sigmoid"))
    model.compile(
        optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"]
    )
    return model


# Main settings
epochs = 20
embedding_dim = 50
maxlen = 100
output_file = "data/output.txt"

df = load_data()

# Run grid search for each source (yelp, amazon, imdb)
for source, frame in df.groupby("source"):
    print("Running grid search for data set :", source)
    sentences = frame["sentence"].values
    y = frame["label"].values

    # Train-test split
    sentences_train, sentences_test, y_train, y_test = train_test_split(
        sentences, y, test_size=0.25, random_state=1000
    )

    # Tokenize words and pad sequences with zeros
    vocab, X_train, X_test = vectorize(sentences_train, sentences_test, maxlen)
    vocab_size = len(vocab)

    # Parameter grid for grid search
    param_grid = dict(
        num_filters=[32, 64, 128],
        kernel_size=[3, 5, 7],
        vocab_size=[vocab_size],
        embedding_dim=[embedding_dim],
        maxlen=[maxlen],
    )
    model = KerasClassifier(
        model=create_model,
        epochs=epochs,
        batch_size=10,
        verbose=False,
        num_filters=32,
        kernel_size=3,
        vocab_size=vocab_size,
        embedding_dim=embedding_dim,
        maxlen=maxlen,
    )
    grid = RandomizedSearchCV(
        estimator=model,
        param_distributions=param_grid,
        cv=4,
        verbose=1,
        n_iter=5,
    )
    grid_result = grid.fit(X_train, y_train)

    # Evaluate testing set
    test_accuracy = grid.score(X_test, y_test)

    # Save and evaluate results
    with open(output_file, "a") as f:
        s = (
            "Running {} data set\nBest Accuracy : "
            "{:.4f}\n{}\nTest Accuracy : {:.4f}\n\n"
        )
        output_string = s.format(
            source,
            grid_result.best_score_,
            grid_result.best_params_,
            test_accuracy,
        )
        print(output_string)
        f.write(output_string)
