import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/student_math_clean.csv")
g3 = df["G3"].dropna()

print(g3.describe())
print("Mode:", g3.mode().tolist())
print("Variance:", g3.var())
print("IQR:", g3.quantile(0.75) - g3.quantile(0.25))

ax = g3.plot(kind="hist", bins=11, edgecolor="black")
ax.set_xlabel("Final mathematics grade (G3)")
ax.set_ylabel("Number of students")
ax.set_title("Distribution of final mathematics grades")
plt.tight_layout()
plt.savefig("02_Saifallah_Descriptive_Statistics/results/figures/g3_histogram.png", dpi=300)
plt.show()
