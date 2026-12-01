from openpyxl import load_workbook
from openpyxl.utils import FORMULAE

print(len(FORMULAE), "formulas supported, for example:", sorted(FORMULAE)[:5])

workbook = load_workbook(filename="reviews-sample.xlsx")
sheet = workbook.active

# Star rating is column "H"
sheet["P2"] = "=AVERAGE(H2:H100)"

# The helpful votes are counted on column "I"
sheet["P3"] = '=COUNTIF(I2:I100, ">0")'

workbook.save(filename="sample_formulas.xlsx")
