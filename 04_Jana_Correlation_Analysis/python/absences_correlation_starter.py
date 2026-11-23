import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import spearmanr, pearsonr

df = pd.read_csv("data/processed/student_math_clean.csv")
rho, p_s = spearmanr(df["absences"], df["G3"], nan_policy="omit")
print("Spearman rho:", rho, "p-value:", p_s)

r, p_p = pearsonr(df["absences"], df["G3"])
print("Pearson r (use only if appropriate):", r, "p-value:", p_p)

plt.scatter(df["absences"], df["G3"], alpha=0.7)
plt.xlabel("School absences")
plt.ylabel("Final mathematics grade (G3)")
plt.title("Absences and final mathematics grade")
plt.tight_layout()
plt.savefig("04_Jana_Correlation_Analysis/results/figures/absences_vs_g3.png", dpi=300)
plt.show()
