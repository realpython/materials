import tensorflow as tf

# Create needed objects
sgd = tf.keras.optimizers.SGD(learning_rate=0.1, momentum=0.9)
var = tf.Variable(2.5)


def cost():
    return 2 + var**2


# Perform optimization
for _ in range(100):
    with tf.GradientTape() as tape:
        loss = cost()
    grads = tape.gradient(loss, [var])
    sgd.apply_gradients(zip(grads, [var]))

# Extract results
print(repr(var.numpy()))
print(repr(cost().numpy()))
