# Integrated Results — Math 105 Statistical Data Analysis

**Project:** Factors Associated with Mathematics Achievement among Secondary School Students  
**Dataset:** UCI Student Performance — mathematics file (`student-mat.csv`)  
**Sample:** N = 395  
**Outcome:** Final mathematics grade (`G3`, range 0–20)

## Executive summary

The clearest and most consistent association with final mathematics grade is the number of previous class failures. Students with no previous failures have a higher G3 distribution than students with one or more previous failures. This finding remains statistically significant after Holm correction across the four pre-specified bivariate hypotheses.

The analysis does not find statistically significant bivariate evidence that G3 differs across study-time categories or is monotonically associated with absences. The unadjusted F–M mean difference is small and nominally significant, but it does not remain significant after the family-wise Holm correction. The multiple regression identifies several adjusted associations, but these remain observational and should not be interpreted causally.

The nested-CV-selected Random Forest modestly improves on a mean-only baseline (MAE 3.07 vs 3.43), but error is concentrated at the grade extremes and no independent external validation sample is available.

## 1. Data quality and sample profile

- Raw file: 395 records × 33 variables.
- Prepared file: 395 records × 34 columns, with `row_id` added and `sex` renamed to `gender`.
- Missing values: 0 in the raw and prepared data.
- Exact duplicate rows: 0.
- All documented range checks passed.
- Raw-to-prepared transformation check: exact match after the documented rename and `row_id` addition.
- No records were removed and no missing values were imputed.
- IQR screening flagged 15 records for `absences` and 13 for `G2`; these records were retained. The maximum observed `absences` value in this supplied mathematics sample is 75.
- Age: mean 16.70 years (SD 1.28), median 17, range 15–22.
- Gender categories: F = 208 (52.66%); M = 187 (47.34%).
- School: GP = 349 (88.35%); MS = 46 (11.65%).

The 38 students with G3 = 0 were retained as valid recorded observations.

## 2. Descriptive statistics for G3

| Statistic | Result |
|---|---:|
| N | 395 |
| Mean | 10.42 |
| Median | 11 |
| Mode | 10 |
| Standard deviation | 4.58 |
| Variance | 20.99 |
| Minimum–maximum | 0–20 |
| Q1–Q3 | 8–14 |
| IQR | 6 |
| Skewness | −0.73 |
| Students with G3 = 0 | 38 |

The distribution is negatively skewed, with a visible concentration of zero grades. No G3 observations were removed.

## 3. Study-time categories and G3

| Weekly study-time category | N | Mean G3 | SD | Median |
|---|---:|---:|---:|---:|
| <2 hours | 105 | 10.05 | 4.96 | 10 |
| 2–5 hours | 198 | 10.17 | 4.22 | 11 |
| 5–10 hours | 65 | 11.40 | 4.64 | 12 |
| >10 hours | 27 | 11.26 | 5.28 | 12 |

One-way ANOVA: **F(3, 391) = 1.73, p = .161, η² = .013**.  
Sensitivity checks: Welch ANOVA p = .196; Kruskal–Wallis H(3) = 7.58, p = .056.  
Levene's test p = .254. ANOVA residuals are non-normal by Shapiro–Wilk (p < .001), so the conclusion is interpreted alongside the bounded grade scale, group sizes, and the non-parametric sensitivity result.

**Conclusion:** There is insufficient evidence of a statistically significant G3 difference across the four study-time categories. The observed mean differences are small.

## 4. Absences and G3

- Absences: mean 5.71 (SD 8.00), median 4, IQR 8, observed range 0–75.
- IQR screening flags: 15 observations; all were retained.
- Spearman correlation: **ρ = .018, p = .725**, bootstrap 95% CI [−.092, .127].
- Pearson sensitivity check: r = .034, p = .497.

**Conclusion:** No statistically detectable monotonic or linear association between absences and G3 was found in this sample. This does not prove that absences have no relationship in other populations or settings.

## 5. F versus M group comparison

| Group | N | Mean G3 | SD | Median |
|---|---:|---:|---:|---:|
| F | 208 | 9.97 | 4.62 | 10 |
| M | 187 | 10.91 | 4.50 | 11 |

Welch t-test: **t(390.57) = −2.07, p = .040** for F minus M.  
Mean difference (F − M) = **−0.95 grade points**, 95% CI [−1.85, −0.05].  
Hedges' g = **−0.21** (small standardized difference).  
Mann–Whitney sensitivity test: U = 17,138, p = .041.

The unadjusted comparison is nominally significant at α = .05, but the Holm-adjusted p-value across the four pre-specified bivariate hypotheses is **.119**.

**Conclusion:** The observed mean difference is small and should be reported cautiously; it does not remain statistically significant after the family-wise correction.

## 6. Previous failures and G3

| Previous failures | N | Mean G3 | SD | Median | IQR |
|---:|---:|---:|---:|---:|---:|
| 0 | 312 | 11.25 | 4.17 | 11 | 4.25 |
| 1 | 50 | 8.12 | 4.71 | 9 | 4.75 |
| 2 | 17 | 6.24 | 4.84 | 8 | 9.00 |
| 3 | 16 | 5.69 | 4.19 | 7 | 9.25 |

Kruskal–Wallis: **H(3) = 53.12, p < .001, ε² = .135**, stratified-bootstrap 95% CI [.091, .191].  
Parametric sensitivity checks agree on the overall difference: one-way ANOVA F(3, 391) = 20.78, p < .001; Welch ANOVA p < .001.

Dunn post-hoc comparisons with Holm adjustment show that the 0-failure group differs significantly from the 1-, 2-, and 3-failure groups (all adjusted p < .001). Differences among the 1-, 2-, and 3-failure groups are not statistically significant after adjustment. The groups with 2 and 3 failures are small (n = 17 and 16), so those pairwise comparisons have limited power.

**Conclusion:** Previous failures are the strongest bivariate signal in this project. The pattern is an association and does not show that previous failures cause a lower final grade.

## 7. Multiple linear regression

The explanatory OLS model includes age, absences, studytime, failures, gender, schoolsup, and paid. Categorical predictors are dummy-coded. Reference categories are documented in `results/tables/regression_reference_categories.csv`. `G1` and `G2` are excluded by design.

- N = 395.
- R² = .188; adjusted R² = .165.
- HC3-robust overall model test: **F(11, 383) = 7.11, p < .001**.
- Breusch–Pagan p = .0025 indicates heteroskedasticity; HC3 robust standard errors and confidence intervals are therefore reported.
- Residual normality is rejected (Shapiro–Wilk p < .001); this is interpreted in light of the bounded, discrete grade outcome and sample size.
- Maximum VIF = 1.61; no severe multicollinearity signal.
- RESET p = .518; this test did not flag the specified quadratic functional-form check.
- 36 observations exceed the Cook's D screening threshold 4/N; maximum Cook's D = .043. These are diagnostic flags, not grounds for automatic deletion.

HC3-robust coefficients (all comparisons are conditional on the other model predictors). Holm-adjusted p-values are calculated across the 11 non-intercept model terms:

| Predictor contrast | Estimate in G3 points | HC3 95% CI | Raw p | Holm p across 11 terms |
|---|---:|---:|---:|---:|
| Studytime 2 vs 1 | +0.13 | [−0.91, 1.17] | .808 | 1.000 |
| Studytime 3 vs 1 | +1.65 | [0.22, 3.09] | .024 | .166 |
| Studytime 4 vs 1 | +0.66 | [−1.53, 2.85] | .556 | 1.000 |
| Failures 1 vs 0 | −2.89 | [−4.36, −1.42] | <.001 | .001 |
| Failures 2 vs 0 | −4.80 | [−7.29, −2.32] | <.001 | .002 |
| Failures 3 vs 0 | −4.81 | [−7.21, −2.41] | <.001 | .001 |
| M vs F | +1.35 | [0.44, 2.25] | .004 | .030 |
| schoolsup yes vs no | −1.21 | [−2.38, −0.04] | .042 | .235 |
| paid yes vs no | +0.35 | [−0.51, 1.20] | .422 | 1.000 |
| Age, per year | −0.42 | [−0.81, −0.02] | .039 | .235 |
| Absences, per absence | +0.06 | [−0.001, 0.128] | .054 | .235 |

After Holm correction across the 11 regression terms, the previous-failure contrasts and the gender coefficient remain statistically significant. The gender coefficient in the adjusted model is a conditional association; it tests a different question from the unadjusted F–M comparison. This is why the bivariate gender comparison can fail the four-test Holm correction (adjusted p = .119) while the conditional gender coefficient remains significant in the regression (adjusted p ≈ .030).

The negative coefficient for `schoolsup` should not be interpreted as evidence that support lowers grades; students receiving extra support may differ systematically because support is targeted. The raw p-values for studytime category 3, age, and schoolsup do not remain significant after correction across the 11 regression terms. Absences and paid are not statistically significant in the adjusted model.

## 8. Exploratory machine-learning extension — nested cross-validation

The predictive extension uses **nested cross-validation**. The outer 5-fold split estimates generalization; the inner 3-fold split selects the model family and hyperparameters using MAE. Candidate families are Ridge, Random Forest, and Extra Trees. Preprocessing is kept inside each scikit-learn pipeline, so scaling and one-hot encoding are fitted only on training folds.

The primary inputs are `age`, `absences`, `studytime`, `failures`, `schoolsup`, and `paid`. `gender`, `G1`, `G2`, and `row_id` are excluded. Random Forest was selected in all five outer folds. The final full-data search also selected Random Forest (60 trees, maximum depth 3, minimum leaf size 5, `max_features=0.8`) for the interactive academic demonstration.

| Procedure | MAE (mean ± fold SD) | RMSE (mean ± fold SD) | R² (mean ± fold SD) |
|---|---:|---:|---:|
| **Nested model-family selection** | **3.069 ± 0.204** | **3.977 ± 0.244** | **0.229 ± 0.097** |
| Fixed Random Forest reference | 3.072 ± 0.221 | 3.963 ± 0.254 | 0.234 ± 0.103 |
| Mean-only baseline | 3.434 ± 0.376 | 4.568 ± 0.405 | −0.008 ± 0.010 |

The nested selection procedure reduces MAE by approximately 10.6% relative to the mean-only baseline. Its advantage over the fixed Random Forest reference is tiny (about 0.003 grade points in mean MAE), so this is a more defensible model-selection and evaluation workflow—not a major predictive breakthrough. Fold standard deviations describe variation across the five outer folds; they are not confidence intervals.

### Out-of-fold error profile

Each student receives one prediction from an outer fold in which that record was held out.

| Observed G3 band | N | MAE | Mean residual (observed − predicted) |
|---|---:|---:|---:|
| 0 | 38 | 6.55 | −6.55 |
| 1–9 | 92 | 2.97 | −2.70 |
| 10–14 | 192 | 1.72 | +0.73 |
| 15–20 | 73 | 4.94 | +4.94 |

The model tends to predict toward the middle: it overpredicts many very low outcomes and underpredicts many high outcomes. This limits individual-level usefulness even though average MAE improves on the baseline.

### Held-out permutation importance

Previous failures and absences show the largest average increase in held-out MAE when shuffled, followed by school support and age. Studytime contributes little additional predictive value in this run; paid classes have near-zero or slightly negative permutation importance. These are predictive diagnostics, not causal effects; correlated predictors can share or mask importance.

### Model status and limitations

The model is an exploratory academic demonstration only. The dataset contains 395 records from two schools in 2005–2006, and no independent school/year or prospective validation set is available. The source does not establish that every predictor is known before the final grade is determined; therefore this is **not a validated early-warning model**. Prediction error is several grade points and is notably higher at the low and high ends of G3. Do not use the model to assess, rank, place, or make intervention decisions about individual students. A neural network/deep-learning model was not added because the sample is too small to justify that added complexity.

## 9. Family-wise correction across the four bivariate hypotheses

| Hypothesis | Raw p-value | Holm-adjusted p-value |
|---|---:|---:|
| Studytime categories vs G3 | .161 | .321 |
| Absences vs G3 | .725 | .725 |
| F vs M comparison | .040 | .119 |
| Previous failures vs G3 | <.001 | <.001 |

Only the previous-failures group difference remains statistically significant after this correction.

## 10. Overall conclusion

Within this 395-record mathematics sample, previous class failures show the clearest and most robust association with final mathematics grade. Studytime categories and absences do not show statistically significant bivariate relationships with G3. The gender mean difference is small and does not survive the Holm correction across the four primary bivariate tests. The multiple regression explains about 18.8% of the sample variation in G3, while the nested-CV-selected Random Forest modestly improves on a mean-only prediction baseline but has substantial error, especially for very low and high observed grades.

## 11. Limitations

1. The records come from two Portuguese secondary schools in 2005–2006; findings should not be generalized automatically to other countries, schools, or years.
2. The study is observational and cannot establish causation.
3. `studytime` is recorded in broad time bands, not exact hours.
4. The failures categories 2 and 3 are small.
5. Unmeasured factors may influence both student background variables and grades.
6. The ML model has no external validation dataset and is not suitable for high-stakes use.
7. The prepared dataset is a working copy with a generated `row_id`; this field is not a real student identifier.

## Reproducibility

Run `py scripts/run_project.py` from the project root. The script writes the reviewed tables, figures, model artifact, dashboard JSON, and environment metadata. See `environment.json` for the actual runtime versions used to generate the supplied outputs.
