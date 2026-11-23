import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor

df = pd.read_csv("data/processed/student_math_clean.csv")

# G1 and G2 are intentionally excluded from the primary explanatory model.
numeric = ["absences", "age"]
categorical = ["studytime", "failures", "sex", "schoolsup", "paid"]

X_num = df[numeric].copy()
X_cat = pd.get_dummies(
    df[categorical].astype("category"),
    drop_first=True,
    dtype=float
)
X = pd.concat([X_num, X_cat], axis=1)
X = sm.add_constant(X)
y = df["G3"].astype(float)

model = sm.OLS(y, X, missing="drop").fit()
print(model.summary())

vif = pd.DataFrame({
    "variable": X.columns,
    "VIF": [
        variance_inflation_factor(X.values, i)
        for i in range(X.shape[1])
    ]
})
print("\nVIF:")
print(vif)

# Add residual-vs-fitted, Q-Q, and influence diagnostics before final reporting.
# Document the reference category used for each categorical predictor.
