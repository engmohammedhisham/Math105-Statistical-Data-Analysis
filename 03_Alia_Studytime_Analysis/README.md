# Alia — Weekly Study Time and G3

## Scope
Compare final mathematics grade (`G3`) across the four original weekly study-time categories.

## Method
- Primary: one-way ANOVA.
- Sensitivity: Welch ANOVA and Kruskal–Wallis.
- Report group sizes, means, SDs, medians, 95% confidence intervals, and effect sizes.
- Treat `studytime` as a four-level ordinal category, not as exact numeric hours.

## Integrated result
One-way ANOVA: F(3, 391) = 1.73, p = .161, η² = .013. The group difference is not statistically significant. Welch ANOVA p = .196; Kruskal–Wallis p = .056.

## Reproducibility
Use `python/Alia_studytime_analysis.ipynb` or the integrated `notebooks/Integrated_Analysis.ipynb`. Run `py scripts/run_project.py` from the project root to regenerate outputs. Python replaces SPSS; Jamovi and additional post-hoc packages are not required.
