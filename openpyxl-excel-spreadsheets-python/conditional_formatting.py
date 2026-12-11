from openpyxl import load_workbook
from openpyxl.formatting.rule import (
    ColorScaleRule,
    DataBarRule,
    IconSetRule,
    Rule,
)
from openpyxl.styles import PatternFill
from openpyxl.styles.differential import DifferentialStyle

FILENAME = "reviews-sample.xlsx"

# Red background for all reviews with less than 3 stars
workbook = load_workbook(filename=FILENAME)
sheet = workbook.active
red_background = PatternFill(fgColor="00FF0000")
diff_style = DifferentialStyle(fill=red_background)
rule = Rule(type="expression", dxf=diff_style)
rule.formula = ["$H1<3"]
sheet.conditional_formatting.add("A1:O100", rule)
workbook.save("sample_conditional_formatting.xlsx")

# Color gradient from red to green on the star ratings, column "H"
workbook = load_workbook(filename=FILENAME)
sheet = workbook.active
color_scale_rule = ColorScaleRule(
    start_type="min",
    start_color="00FF0000",  # Red
    end_type="max",
    end_color="0000FF00",  # Green
)
sheet.conditional_formatting.add("H2:H100", color_scale_rule)
workbook.save(filename="sample_conditional_formatting_color_scale.xlsx")

# Two gradients: red to yellow, then yellow to green
workbook = load_workbook(filename=FILENAME)
sheet = workbook.active
color_scale_rule = ColorScaleRule(
    start_type="num",
    start_value=1,
    start_color="00FF0000",  # Red
    mid_type="num",
    mid_value=3,
    mid_color="00FFFF00",  # Yellow
    end_type="num",
    end_value=5,
    end_color="0000FF00",  # Green
)
sheet.conditional_formatting.add("H2:H100", color_scale_rule)
workbook.save(filename="sample_conditional_formatting_color_scale_3.xlsx")

# Icon set
workbook = load_workbook(filename=FILENAME)
sheet = workbook.active
icon_set_rule = IconSetRule("5Arrows", "num", [1, 2, 3, 4, 5])
sheet.conditional_formatting.add("H2:H100", icon_set_rule)
workbook.save("sample_conditional_formatting_icon_set.xlsx")

# Data bar
workbook = load_workbook(filename=FILENAME)
sheet = workbook.active
data_bar_rule = DataBarRule(
    start_type="num",
    start_value=1,
    end_type="num",
    end_value="5",
    color="0000FF00",  # Green
)
sheet.conditional_formatting.add("H2:H100", data_bar_rule)
workbook.save("sample_conditional_formatting_data_bar.xlsx")
