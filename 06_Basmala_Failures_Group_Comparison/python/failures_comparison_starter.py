import pandas as pd
from scipy import stats

df = pd.read_csv("data/processed/student_math_clean.csv")
print(df.groupby("failures")["G3"].agg(["count", "mean", "std", "median"]))

groups = [g["G3"].dropna().to_numpy()
          for _, g in df.groupby("failures")]

if len(groups) >= 2:
    print("Levene test:", stats.levene(*groups))
    print("One-way ANOVA (reference result):", stats.f_oneway(*groups))
    print("Kruskal-Wallis (reference result):", stats.kruskal(*groups))

# Check actual group sizes before deciding on a test or any category handling.
# Add suitable post-hoc testing and an effect size if required.
