# Jana — Absences and G3 Correlation

## Scope
Evaluate whether the number of school absences is associated with final mathematics grade (`G3`).

## Method
- Primary: Spearman rank correlation because absences are strongly right-skewed and contain many ties.
- Sensitivity: Pearson correlation.
- Report a bootstrap 95% confidence interval for Spearman's rho.
- Screen potential IQR outliers but retain all valid records.

## Integrated result
Spearman ρ = .018, p = .725, bootstrap 95% CI [−.092, .127]. Pearson r = .034, p = .497. No statistically detectable bivariate association was found in this sample.

## Reproducibility
Use `python/absences_correlation_analysis.ipynb` or `notebooks/Integrated_Analysis.ipynb`. Run `py scripts/run_project.py` from the project root.
