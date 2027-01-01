"""Print a recursive data structure with print() and pprint()."""

from pprint import pprint

A = {}
B = {"link": A}
A["link"] = B

print(A)
pprint(A)
