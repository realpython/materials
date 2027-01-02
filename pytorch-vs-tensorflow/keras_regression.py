from keras.layers import Dense, Input
from keras.models import Sequential

from data import X_train, y_train

model = Sequential(
    [
        Input(shape=(10,)),
        Dense(10, activation="relu"),
        Dense(1),
    ]
)

model.compile(optimizer="sgd", loss="mean_squared_error")

model.fit(X_train, y_train, epochs=10)
