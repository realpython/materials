from openpyxl import load_workbook

workbook = load_workbook(filename="hello_world.xlsx")
sheet = workbook.active


def print_rows():
    for row in sheet.iter_rows(values_only=True):
        print(row)


# Update a cell value
cell = sheet["A1"]
print(cell)
print(repr(cell.value))
cell.value = "hey"
print(repr(cell.value))
cell.value = "hello"

# Adding a value to row 10 creates the rows in between
print_rows()
sheet["B10"] = "test"
print_rows()
sheet.delete_rows(idx=2, amount=9)

# Insert a column before the existing column 1 ("A")
sheet.insert_cols(idx=1)
print_rows()

# Insert 5 columns between column 2 ("B") and 3 ("C")
sheet.insert_cols(idx=3, amount=5)
print_rows()

# Delete the created columns
sheet.delete_cols(idx=3, amount=5)
sheet.delete_cols(idx=1)
print_rows()

# Insert a new row in the beginning
sheet.insert_rows(idx=1)
print_rows()

# Insert 3 new rows in the beginning
sheet.insert_rows(idx=1, amount=3)
print_rows()

# Delete the first 4 rows
sheet.delete_rows(idx=1, amount=4)
print_rows()
