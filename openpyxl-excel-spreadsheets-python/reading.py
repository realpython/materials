from openpyxl import load_workbook

workbook = load_workbook(filename="reviews-sample.xlsx")
print(workbook.sheetnames)

sheet = workbook.active
print(sheet)
print(repr(sheet.title))

# Retrieve cells and their values
print(sheet["A1"])
print(repr(sheet["A1"].value))
print(repr(sheet["F10"].value))

# Retrieve a cell using index notation
print(sheet.cell(row=10, column=6))
print(repr(sheet.cell(row=10, column=6).value))
