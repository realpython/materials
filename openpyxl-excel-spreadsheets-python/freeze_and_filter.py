from openpyxl import load_workbook

workbook = load_workbook(filename="reviews-sample.xlsx")
sheet = workbook.active
sheet.freeze_panes = "C2"
workbook.save("sample_frozen.xlsx")

workbook = load_workbook(filename="reviews-sample.xlsx")
sheet = workbook.active

# Check the used spreadsheet space using the attribute "dimensions"
print(sheet.dimensions)

sheet.auto_filter.ref = "A1:O100"
workbook.save(filename="sample_with_filters.xlsx")
