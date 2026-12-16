"""Symmetric difference of two counters. Requires Python 3.15 or later."""

from collections import Counter

sales_day1 = Counter(apple=4, orange=9, banana=4)
sales_day2 = Counter(apple=10, orange=8, banana=6)

# Sales difference in either direction (Python 3.15+)
print(sales_day1 ^ sales_day2)
