import tensorflow as tf

tf.compat.v1.disable_eager_execution()

x = tf.compat.v1.placeholder(tf.float32, name="x")
y = tf.compat.v1.placeholder(tf.float32, name="y")

multiply = tf.math.multiply(x, y)

with tf.compat.v1.Session() as session:
    m = session.run(
        multiply, feed_dict={x: [[2.0, 4.0, 6.0]], y: [[1.0], [3.0], [5.0]]}
    )
    print(m)
