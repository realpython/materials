import pandas as pd

marks = {
    "Robert": [60, 75, 90],
    "Mary": [78, 55, 87],
    "Kate": [47, 96, 85],
    "John": [68, 88, 69],
}

marks_df = pd.DataFrame(marks, index=["Physics", "Math", "English"])

print(marks_df)
print(len(marks_df))
print(marks_df.shape)
