"""Solve the resource allocation problem with SciPy.

Covers the "Solving the Resource Allocation Problem With SciPy" section of
https://realpython.com/linear-programming-python/
"""

from scipy.optimize import linprog

# Coefficients of the objective function: minimize the negated profit
obj = [-20, -12, -40, -25]

# fmt: off
lhs_ineq = [[1, 1, 1, 1],  # Manpower
            [3, 2, 1, 0],  # Material A
            [0, 1, 2, 3]]  # Material B

rhs_ineq = [ 50,  # Manpower
            100,  # Material A
             90]  # Material B
# fmt: on

opt = linprog(c=obj, A_ub=lhs_ineq, b_ub=rhs_ineq, method="highs")
print(opt)

print("\nIndividual attributes:")
print(opt.fun)
print(opt.x)
print(opt.slack)
print(opt.status, opt.success)
