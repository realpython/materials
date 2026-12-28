"""Solve the resource allocation problem with a logical constraint.

Covers the "Modeling a Logical Constraint With Binary Variables" section of
https://realpython.com/linear-programming-python/

The factory can't produce the first and third products in parallel, so
two binary variables decide which of them gets produced at all.
"""

from pulp import LpMaximize, LpProblem, lpSum

model = LpProblem(name="resource-allocation", sense=LpMaximize)

# Define the decision variables
x = {i: model.add_variable(name=f"x{i}", lowBound=0) for i in range(1, 5)}
y = {i: model.add_variable(name=f"y{i}", cat="Binary") for i in (1, 3)}

# Add constraints
model += (lpSum(x.values()) <= 50, "manpower")
model += (3 * x[1] + 2 * x[2] + x[3] <= 100, "material_a")
model += (x[2] + 2 * x[3] + 3 * x[4] <= 90, "material_b")

M = 100
model += (x[1] <= y[1] * M, "x1_constraint")
model += (x[3] <= y[3] * M, "x3_constraint")
model += (y[1] + y[3] <= 1, "y_constraint")

# Set objective
model += 20 * x[1] + 12 * x[2] + 40 * x[3] + 25 * x[4]

# Solve the optimization problem
stats = model.solve()

# CBC reports this mixed-integer solve as "GapLimit" because it stopped
# as soon as the gap to the best bound was within tolerance. The gap is
# zero here, so the solution is optimal.
print(f"status: {stats.status}, {stats.status_str}")
print(f"objective: {model.objective.value()}")

for var in model.variables():
    print(f"{var.name}: {var.value()}")

for constraint in model.constraints():
    print(f"{constraint.name}: {constraint.value()}")

print(f"has solution: {stats.has_solution}, relative gap: {stats.gap_rel}")
