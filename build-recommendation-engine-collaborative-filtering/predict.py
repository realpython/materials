from load_data import data
from recommender import algo

training_set = data.build_full_trainset()

algo.fit(training_set)

prediction = algo.predict("E", 2)
print(repr(prediction.est))
