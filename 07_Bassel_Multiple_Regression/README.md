# Bassel — Multiple Linear Regression

## Scope
Estimate adjusted associations between selected student factors and final mathematics grade (`G3`).

## Predictors
- Numeric: age, absences.
- Categorical: studytime, failures, gender, schoolsup, paid.
- `G1` and `G2` are deliberately excluded to avoid prior-grade leakage.
- Reference categories are documented in `results/tables/regression_reference_categories.csv`.

## Method and diagnostics
OLS regression with HC3 robust standard errors and confidence intervals. Diagnostics include Breusch–Pagan, residual normality, RESET, VIF, Durbin–Watson, and Cook's distance. A Holm correction is reported across the 11 non-intercept coefficient tests.

## Integrated result
R² = .188; adjusted R² = .165; HC3 robust overall F(11, 383) = 7.11, p < .001. Heteroskedasticity is detected (Breusch–Pagan p = .0025), so HC3 inference is reported. Maximum VIF = 1.61.

## Reproducibility
Use `python/multiple_regression_analysis.ipynb` or the integrated notebook. Run `py scripts/run_project.py` from the project root.
