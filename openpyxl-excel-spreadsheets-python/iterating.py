from openpyxl import load_workbook

workbook = load_workbook(filename="reviews-sample.xlsx")
sheet = workbook.active

# Slice the data with a combination of columns and rows
print(sheet["A1:C2"])

# Get all cells from column A
print(len(sheet["A"]), "cells in column A")

# Get all cells for a range of columns
print(len(sheet["A:B"]), "columns in A:B")

# Get all cells from row 5
print(len(sheet[5]), "cells in row 5")

# Get all cells for a range of rows
print(len(sheet[5:6]), "rows in 5:6")

for row in sheet.iter_rows(min_row=1, max_row=2, min_col=1, max_col=3):
    print(row)

for column in sheet.iter_cols(min_row=1, max_row=2, min_col=1, max_col=3):
    print(column)

for value in sheet.iter_rows(
    min_row=1, max_row=2, min_col=1, max_col=3, values_only=True
):
    print(value)

# Iterate through the whole dataset
for row in sheet.rows:
    print(row[0], "...", row[-1])
