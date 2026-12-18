"""Sorting and filtering a DataFrame."""

from candidates import create_scores

df = create_scores()

# Sorting
print(df.sort_values(by="js-score", ascending=False))
print(df.sort_values(by=["total", "py-score"], ascending=[False, False]))

# Filtering
filter_ = df["django-score"] >= 80
print(filter_)
print(df[filter_])

print(df[(df["py-score"] >= 80) & (df["js-score"] >= 80)])

print(df["django-score"].where(cond=df["django-score"] >= 80, other=0.0))
