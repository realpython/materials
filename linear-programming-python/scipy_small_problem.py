"""Solve the small linear programming problem with SciPy.

Covers the "Using SciPy" section of
https://realpython.com/linear-programming-python/
"""

from scipy.optimize import linprog

# Coefficients of the objective function: minimize -z = -x - 2y
obj = [-1, -2]

# fmt: off
lhs_ineq = [[ 2,  1],  # Red constraint left side
            [-4,  5],  # Blue constraint left side
            [ 1, -2]]  # Yellow constraint left side

rhs_ineq = [20,  # Red constraint right side
            10,  # Blue constraint right side
             2]  # Yellow constraint right side
# fmt: on

lhs_eq = [[-1, 5]]  # Green constraint left side
rhs_eq = [15]  # Green constraint right side

# Bounds of x and y (redundant, because these are the defaults)
bnd = [(0, float("inf")), (0, float("inf"))]

opt = linprog(
    c=obj,
    A_ub=lhs_ineq,
    b_ub=rhs_ineq,
    A_eq=lhs_eq,
    b_eq=rhs_eq,
    bounds=bnd,
    method="highs",
)
print(opt)

print("\nIndividual attributes:")
print(opt.fun)
print(opt.success)
print(opt.x)
print(opt.slack)

# Drop the equality (green) constraint
print("\nWithout the equality constraint:")
opt = linprog(c=obj, A_ub=lhs_ineq, b_ub=rhs_ineq, bounds=bnd, method="highs")
print(opt)
