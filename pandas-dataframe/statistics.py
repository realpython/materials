"""Determining data statistics."""

from candidates import create_scores

df = create_scores()

print(df.describe())

print(df.mean(numeric_only=True))
print(repr(df["py-score"].mean()))

print(df.std(numeric_only=True))
print(repr(df["py-score"].std()))
