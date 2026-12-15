import numpy as np
from keras.layers import TextVectorization

maxlen = 100


def vectorize(sentences_train, sentences_test, maxlen=maxlen):
    vectorize_layer = TextVectorization(
        max_tokens=5000, output_mode="int", output_sequence_length=maxlen
    )
    vectorize_layer.adapt(sentences_train)
    X_train = np.array(vectorize_layer(sentences_train))
    X_test = np.array(vectorize_layer(sentences_test))
    return vectorize_layer.get_vocabulary(), X_train, X_test


if __name__ == "__main__":
    from data_loading import load_data, split_source

    df = load_data()
    sentences_train, sentences_test, y_train, y_test = split_source(df)

    vectorize_layer = TextVectorization(max_tokens=5000, output_mode="int")
    vectorize_layer.adapt(sentences_train)
    vocab = vectorize_layer.get_vocabulary()
    print(len(vocab))
    print(vocab[:2])
    print(sentences_train[2])
    print(repr(np.array(vectorize_layer([sentences_train[2]]))))

    for word in ["the", "all", "happy", "sad"]:
        print("{}: {}".format(word, vocab.index(word)))

    vocab, X_train, X_test = vectorize(sentences_train, sentences_test)
    print(X_train.shape)
    print(X_train[0, :])
