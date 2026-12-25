# Basmala — Previous Failures and G3

## Scope
Compare final mathematics grade (`G3`) across the original `failures` categories (0, 1, 2, 3).

## Method
- Primary: Kruskal–Wallis.
- Post-hoc: Dunn pairwise comparisons with Holm adjustment.
- Sensitivity: one-way ANOVA and Welch ANOVA.
- Report effect size and bootstrap confidence interval.
- Keep the original four categories; do not merge 2 and 3 without approval.

## Integrated result
Kruskal–Wallis H(3) = 53.12, p < .001, ε² = .135, stratified-bootstrap 95% CI [.091, .191]. The 0-failure group differs from the 1-, 2-, and 3-failure groups after Dunn–Holm adjustment. The 2- and 3-failure groups are small (n = 17 and 16).

## Reproducibility
Use `python/Basmala_Failures_vs_G3_Analysis.ipynb` or the integrated notebook. Run `py scripts/run_project.py` from the project root. Python replaces SPSS; Jamovi is not used.
