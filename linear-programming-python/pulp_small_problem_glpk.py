"""Solve the small linear programming problem with PuLP and GLPK.

Covers the "Switching to GLPK" section of
https://realpython.com/linear-programming-python/

This script needs the GLPK solver installed on your system. See the
tutorial for the installation steps on each platform.
"""

from pulp import GLPK, LpMaximize, LpProblem, lpSum

# Create the model
model = LpProblem(name="small-problem", sense=LpMaximize)

# Initialize the decision variables
x = model.add_variable(name="x", lowBound=0)
y = model.add_variable(name="y", lowBound=0)

# Add the constraints to the model
model += (2 * x + y <= 20, "red_constraint")
model += (4 * x - 5 * y >= -10, "blue_constraint")
model += (-x + 2 * y >= -2, "yellow_constraint")
model += (-x + 5 * y == 15, "green_constraint")

# Add the objective function to the model
model += lpSum([x, 2 * y])

# Solve the problem
stats = model.solve(solver=GLPK(msg=False))

print(f"status: {stats.status}, {stats.status_str}")
print(f"objective: {model.objective.value()}")

for var in model.variables():
    print(f"{var.name}: {var.value()}")

for constraint in model.constraints():
    print(f"{constraint.name}: {constraint.value()}")

print(f"solver: {model.solver}")
