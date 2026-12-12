# Step 1: Import packages
import numpy as np
import statsmodels.api as sm

# Step 2: Get data
x = np.arange(10).reshape(-1, 1)
y = np.array([0, 1, 0, 0, 1, 1, 1, 1, 1, 1])
x = sm.add_constant(x)
print(x)
print(y)

# Step 3: Create a model and train it
model = sm.Logit(y, x)
result = model.fit(method="newton")
print(result.params)

# Step 4: Evaluate the model
print(result.predict(x))
print((result.predict(x) >= 0.5).astype(int))
print(result.pred_table())
print(result.summary())
print(result.summary2())
