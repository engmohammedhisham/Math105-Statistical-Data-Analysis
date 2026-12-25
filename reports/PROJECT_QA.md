# Project QA Review — Findings, Repairs and Verification

## Overall status

**Share with caveats / needs final team review.** The integrated Python pipeline, statistical outputs, nested-CV-selected Random Forest model, local prediction API, and single-page dashboard are present. Python has replaced SPSS in the active workflow; instructor acceptance remains an external dependency only if the course rubric explicitly mandates SPSS output. Team-member confirmation of contributions and presentation roles is also pending.

## Core project corrections

1. Python is the sole active statistical-computing environment instead of SPSS; Jamovi is not used. The original `.sps` starter files are archived and inactive. If the rubric explicitly mandates SPSS output, obtain instructor acceptance of the substitution before submission.
2. The integrated pipeline consistently uses the prepared `gender` field and project-relative paths.
3. Missing descriptive, inferential, regression and model-evaluation workstreams are now integrated with reproducible scripts and tables.
4. The raw mathematics source is preserved; no records are removed or imputed. The prepared copy has 395 rows, 34 columns, a generated row index, and a renamed `gender` field.
5. The data-quality table contains 12 automated checks; all 12 currently pass, including raw/prepared shape, missingness, duplicates, transformation match, row-index sequence, G3 range and selected category/range checks.
6. The ML evaluation uses nested 5-fold outer / 3-fold inner CV, with Ridge, Random Forest and Extra Trees compared inside the training folds.
7. The dashboard now includes inferential tables, regression diagnostics, model-selection stability, held-out error profiles, quality checks, full variable dictionary, references, data explorer and export actions.

## Current model evidence

| Procedure | MAE | RMSE | R² |
|---|---:|---:|---:|
| Nested model-family selection | 3.069 ± 0.204 | 3.977 ± 0.244 | 0.229 ± 0.097 |
| Fixed Random Forest | 3.072 ± 0.221 | 3.963 ± 0.254 | 0.234 ± 0.103 |
| Mean baseline | 3.434 ± 0.376 | 4.568 ± 0.405 | −0.008 ± 0.010 |

Random Forest was selected in all five outer folds. The nested procedure improves MAE by about 10.6% versus the mean baseline, but only marginally versus the fixed RF reference. Error is much higher at observed G3=0 (MAE 6.55) and G3=15–20 (MAE 4.94), so the average score alone is not enough. No external school/year validation exists, and the source does not establish that every predictor is available before the final grade; do not call this a validated early-warning model.

## Dashboard and API verification

- Python files compile successfully.
- Generated dashboard HTML contains no unresolved data placeholder.
- Inline JavaScript passes `node --check`; HTML IDs are unique.
- Dashboard payload contains 395 records × 34 fields and 34 variable-dictionary entries.
- Local API health endpoint returned `model_loaded: true`, model `RandomForestRegressor`, and nested-CV MAE 3.069.
- A real POST prediction request returned a numeric G3 estimate (11.6353) for the test profile.
- Local HTTP serving returned the dashboard page with status 200.
- A rendered browser review of charts and filter interactions could not be completed in this execution environment because Chromium navigation to localhost was blocked by the environment. The user should visually confirm the charts load from the official amCharts CDN in their own browser.

## Remaining actions before submission

1. If SPSS output is explicitly mandated by the course rubric, obtain instructor acceptance of the Python substitution.
2. Have each named member review their assigned section and confirm actual contribution/speaking role.
3. Generate the final presentation, verify every spoken number against the latest tables, and rehearse to the allotted time.
4. Confirm presenter order and any required student IDs.
