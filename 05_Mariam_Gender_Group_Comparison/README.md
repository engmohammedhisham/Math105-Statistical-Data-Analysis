# Mariam — F and M Group Comparison

## Scope
Compare final mathematics grade (`G3`) between the F and M categories recorded in the source data.

## Method
- Primary: Welch independent-samples t-test.
- Sensitivity: Mann–Whitney U.
- Report group descriptives, mean difference, 95% confidence interval, and Hedges' g.
- Also report Holm correction across the four pre-specified bivariate hypotheses.

## Integrated result
F mean = 9.97 (n = 208); M mean = 10.91 (n = 187). Welch t(390.57) = −2.07, p = .040; mean difference F − M = −0.95, 95% CI [−1.85, −0.05], Hedges' g = −0.21. After Holm correction across the four primary bivariate tests, adjusted p = .119.

## Reproducibility
Use `python/Mariam_gender_analysis.ipynb` or the integrated notebook. Run `py scripts/run_project.py` from the project root.
