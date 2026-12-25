# Methodology Decisions and Reporting Rules

## Dataset and scope
- Use `student-mat.csv` only; do not merge the Portuguese-language file.
- Outcome: `G3`, final mathematics grade (0–20).
- The prepared dataset adds a sequential `row_id` and renames `sex` to `gender`.
- `row_id` is an administrative row number, not a student identifier or predictor.
- Preserve all valid records and all flagged outliers.

## Variable treatment
- `studytime`: ordinal category (1–4), treated as categorical in group comparison and regression. The codes are not exact hours.
- `failures`: original UCI categories (0, 1, 2, 3), treated as categorical in group comparison and regression.
- `gender`, `schoolsup`, `paid`: nominal categorical predictors.
- `age`, `absences`: numeric predictors in the planned OLS model.
- `G1` and `G2`: excluded from the primary explanatory regression and the machine-learning model to avoid prior-grade leakage.

## Inferential analyses
- G3 distribution: N, mean, median, mode, SD, variance, range, quartiles, IQR, skewness, frequency table, histogram, and boxplot.
- Studytime vs G3: one-way ANOVA is the planned primary comparison; Welch ANOVA and Kruskal–Wallis are sensitivity checks. Report effect size.
- Absences vs G3: Spearman correlation is primary because absences are strongly right-skewed and contain many ties; Pearson is a sensitivity check.
- F vs M: Welch independent-samples t-test is primary; Mann–Whitney U is a sensitivity check. Report the mean difference, 95% CI, and Hedges' g.
- Previous failures vs G3: Kruskal–Wallis is primary because G3 is non-normal within groups and two categories are small; Dunn post-hoc comparisons use Holm adjustment. ANOVA and Welch ANOVA are sensitivity checks.
- Across the four pre-specified bivariate hypotheses, a Holm correction is reported as a family-wise sensitivity check. A separate Holm correction is also reported across the 11 non-intercept HC3 regression coefficient tests; this is a different testing family from the four bivariate hypotheses.

## Regression
- Multiple OLS regression uses age, absences, studytime, failures, gender, schoolsup, and paid.
- Categorical predictors use reference coding; the reference categories are documented in `results/tables/regression_reference_categories.csv`.
- Heteroskedasticity is checked. HC3 robust standard errors and confidence intervals are reported.
- Report residual normality, RESET, VIF, and Cook's distance. Influence flags are diagnostic prompts, not automatic deletion rules.
- Interpret coefficients as adjusted associations, never causal effects.

## Machine learning
- The ML model is a separate exploratory predictive extension, not an explanatory or causal model.
- Candidate families: Ridge, Random Forest, and Extra Trees; a mean-only DummyRegressor is the baseline.
- Use nested cross-validation: shuffled 5-fold outer evaluation and 3-fold inner model-family / hyperparameter selection using MAE.
- Candidate model families: Ridge, Random Forest and Extra Trees.
- Keep preprocessing inside each scikit-learn pipeline to prevent preprocessing leakage across folds.
- Inputs: age, absences, studytime, failures, schoolsup, and paid. Exclude `gender`, `G1`, `G2`, and `row_id` from the primary model.
- Report MAE, RMSE, and R² as mean ± standard deviation across the five outer folds; these are not confidence intervals.
- Compute permutation importance only on outer held-out folds. It is predictive, not causal.
- Report error by observed grade band to expose uneven performance at the outcome extremes.
- No independent external school/year or prospective validation set is available. Predictor timing is not established, so this is not a validated early-warning model.
- The final nested-CV-selected pipeline is refitted on all records only for the in-dashboard academic demonstration; its performance claim comes from outer held-out folds, not training fit.

## Statistical language
- Use `p < .001`, never `p = .000`.
- Report exact p-values when available.
- A non-significant result is not proof of no relationship.
- Do not claim that studying more, absences, gender, previous failures, or school support causes a grade outcome.
