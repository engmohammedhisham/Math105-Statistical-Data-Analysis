import pandas as pd
from scipy import stats

df = pd.read_csv("data/processed/student_math_clean.csv")
print(df.groupby("studytime")["G3"].agg(["count", "mean", "std", "median"]))

groups = [g["G3"].dropna().to_numpy()
          for _, g in df.groupby("studytime")]

if len(groups) >= 2:
    print("Levene test:", stats.levene(*groups))
    print("One-way ANOVA (reference result):", stats.f_oneway(*groups))
    print("Kruskal-Wallis (reference result):", stats.kruskal(*groups))

# Select the final inferential method only after checking assumptions.
# Add an appropriate post-hoc procedure if the overall test warrants it.
