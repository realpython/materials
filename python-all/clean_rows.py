import csv
from pprint import pprint

with open("employees.csv", "r") as csv_file:
    raw_data = list(csv.reader(csv_file))

# Before cleaning
pprint(raw_data)

clean_data = list(filter(all, raw_data))

# After cleaning
pprint(clean_data)

# The same cleanup with a list comprehension
clean_data = [row for row in raw_data if all(row)]
pprint(clean_data)
