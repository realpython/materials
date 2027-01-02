import tensorflow as tf

x = [[2.0, 4.0, 6.0]]
y = [[1.0], [3.0], [5.0]]
m = tf.math.multiply(x, y)

print(repr(m))
