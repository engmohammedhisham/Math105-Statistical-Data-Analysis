import pandas as pd

# Run from the repository root after placing student-mat.csv in data/raw/
source = "data/raw/student-mat.csv"
df = pd.read_csv(source, sep=";")

print("Rows, columns:", df.shape)
print("\nMissing values by column:")
print(df.isna().sum())

print("\nPotential exact duplicate rows:", df.duplicated().sum())
print("\nNumeric summary:")
print(df.describe(include="all").T)

# Do not delete rows automatically.
# Review every potential duplicate or outlier and document the decision.

df.insert(0, "row_id", range(1, len(df) + 1))
df.to_csv("data/processed/student_math_clean.csv", index=False)
