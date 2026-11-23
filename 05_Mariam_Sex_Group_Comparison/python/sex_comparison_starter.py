import pandas as pd
from scipy import stats

df = pd.read_csv("data/processed/student_math_clean.csv")
f = df.loc[df["sex"] == "F", "G3"].dropna()
m = df.loc[df["sex"] == "M", "G3"].dropna()

print("F summary:\n", f.describe())
print("M summary:\n", m.describe())
print("Welch t-test:", stats.ttest_ind(f, m, equal_var=False))
print("Mann-Whitney U:", stats.mannwhitneyu(f, m, alternative="two-sided"))

# Choose the final test after inspecting distributions and assumptions.
# Add a confidence interval and effect size to the final report.
