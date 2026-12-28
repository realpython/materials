"""Solve the resource allocation problem with PuLP.

Covers the "Solving the Resource Allocation Problem With PuLP" section of
https://realpython.com/linear-programming-python/
"""

from pulp import LpMaximize, LpProblem, lpSum

# Define the model
model = LpProblem(name="resource-allocation", sense=LpMaximize)

# Define the decision variables
x = {i: model.add_variable(name=f"x{i}", lowBound=0) for i in range(1, 5)}

# Add constraints
model += (lpSum(x.values()) <= 50, "manpower")
model += (3 * x[1] + 2 * x[2] + x[3] <= 100, "material_a")
model += (x[2] + 2 * x[3] + 3 * x[4] <= 90, "material_b")

# Set the objective
model += 20 * x[1] + 12 * x[2] + 40 * x[3] + 25 * x[4]

# Solve the optimization problem
stats = model.solve()

# Get the results
print(f"status: {stats.status}, {stats.status_str}")
print(f"objective: {model.objective.value()}")

for var in x.values():
    print(f"{var.name}: {var.value()}")

for constraint in model.constraints():
    print(f"{constraint.name}: {constraint.value()}")
