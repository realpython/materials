import matplotlib.pyplot as plt

from abalone import load_abalone

abalone = load_abalone()
print(abalone.head())

abalone["Rings"].hist(bins=15)
plt.show()

correlation_matrix = abalone.corr()
print(correlation_matrix["Rings"])
