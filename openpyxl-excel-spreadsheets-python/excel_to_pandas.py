import pandas as pd
from openpyxl import load_workbook

from mapping import REVIEW_ID

workbook = load_workbook(filename="reviews-sample.xlsx")
sheet = workbook.active

# Convert the sheet into a DataFrame as is
values = sheet.values
df = pd.DataFrame(values)
print(df.shape)

# Add the correct headers and use the review ID as the index
data = sheet.values

# Set the first row as the columns for the DataFrame
cols = next(data)
data = list(data)

# Set the field "review_id" as the indexes for each row
idx = [row[REVIEW_ID] for row in data]

df = pd.DataFrame(data, index=idx, columns=cols)

print(df.columns)

# Get first 10 reviews' star rating
print(df["star_rating"][:10])

# Grab review with id "R2EQL1V1L6E0C9", using the index
print(df.loc["R2EQL1V1L6E0C9"])
