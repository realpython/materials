import tensorflow as tf

from data import X_train, y_train


class TwoLayerRegressionModel(tf.Module):
    def __init__(self):
        self.dense1_weights = tf.Variable(
            tf.random.normal([10, 10]), name="dense1_weights"
        )
        self.dense1_bias = tf.Variable(tf.zeros([10]), name="dense1_bias")

        self.dense2_weights = tf.Variable(
            tf.random.normal([10, 1]), name="dense2_weights"
        )
        self.dense2_bias = tf.Variable(tf.zeros([1]), name="dense2_bias")

    def __call__(self, x):
        x = tf.nn.relu(tf.matmul(x, self.dense1_weights) + self.dense1_bias)
        return tf.matmul(x, self.dense2_weights) + self.dense2_bias


model = TwoLayerRegressionModel()

optimizer = tf.optimizers.SGD(learning_rate=0.01)
loss_function = tf.losses.MeanSquaredError()


def train_step(inputs, outputs):
    with tf.GradientTape() as tape:
        predictions = model(inputs)
        loss = loss_function(outputs, predictions)
    gradients = tape.gradient(loss, model.trainable_variables)
    optimizer.apply_gradients(zip(gradients, model.trainable_variables))
    return loss


for epoch in range(10):
    for i in range(len(X_train)):
        loss = train_step(X_train[i : i + 1], y_train[i : i + 1])
    print(f"Epoch {epoch}, Loss: {loss.numpy()}")
