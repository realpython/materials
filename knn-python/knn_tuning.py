from math import sqrt

from sklearn.ensemble import BaggingRegressor
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.neighbors import KNeighborsRegressor

from abalone import load_features_and_target

X, y = load_features_and_target()
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=12345
)


def rmse(model, X, y):
    return sqrt(mean_squared_error(y, model.predict(X)))


# Tune k with GridSearchCV
parameters = {"n_neighbors": range(1, 50)}
gridsearch = GridSearchCV(KNeighborsRegressor(), parameters)
gridsearch.fit(X_train, y_train)
print(gridsearch.best_params_)
print(f"Training RMSE: {rmse(gridsearch, X_train, y_train)}")
print(f"Test RMSE: {rmse(gridsearch, X_test, y_test)}")

# Tune k and the weighting of the neighbors
parameters = {
    "n_neighbors": range(1, 50),
    "weights": ["uniform", "distance"],
}
gridsearch = GridSearchCV(KNeighborsRegressor(), parameters)
gridsearch.fit(X_train, y_train)
print(gridsearch.best_params_)
print(f"Test RMSE: {rmse(gridsearch, X_test, y_test)}")

# Bag the tuned kNN model
best_k = gridsearch.best_params_["n_neighbors"]
best_weights = gridsearch.best_params_["weights"]
bagged_knn = KNeighborsRegressor(n_neighbors=best_k, weights=best_weights)
bagging_model = BaggingRegressor(bagged_knn, n_estimators=100)
bagging_model.fit(X_train, y_train)
print(f"Bagging test RMSE: {rmse(bagging_model, X_test, y_test)}")
