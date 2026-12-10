# Step 1: Import packages
import numpy as np
import statsmodels.api as sm

# Step 2: Provide data and transform inputs
x = [
    [0, 1], [5, 1], [15, 2], [25, 5],
    [35, 11], [45, 15], [55, 34], [60, 35],
]  # fmt: skip
y = [4, 5, 20, 14, 32, 22, 38, 43]
x, y = np.array(x), np.array(y)
x = sm.add_constant(x)
print(x)
print(y)

# Step 3: Create a model and fit it
model = sm.OLS(y, x)
results = model.fit()

# Step 4: Get results
print(results.summary())
print(f"coefficient of determination: {results.rsquared}")
print(f"adjusted coefficient of determination: {results.rsquared_adj}")
print(f"regression coefficients: {results.params}")

# Step 5: Predict response
print(f"predicted response:\n{results.fittedvalues}")
print(f"predicted response:\n{results.predict(x)}")

x_new = sm.add_constant(np.arange(10).reshape((-1, 2)))
print(x_new)
y_new = results.predict(x_new)
print(y_new)
