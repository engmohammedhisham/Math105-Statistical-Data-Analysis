# Project Status — 22 December 2026

## Technical deliverables

| Workstream | Status | Evidence |
|---|---|---|
| Data preparation and quality audit | Integrated | `results/tables/data_quality_checks.csv`, `iqr_outlier_assessment.csv` |
| G3 descriptive statistics | Integrated | `results/tables/g3_descriptive_statistics.csv`, frequency table and figures |
| Studytime, absences, gender and failures | Integrated | Primary tests, sensitivity analyses, effect sizes and Holm corrections |
| Multiple regression | Integrated | OLS, HC3 robust inference, diagnostics, VIF and coefficient table |
| ML model selection | Integrated | Nested 5-fold outer / 3-fold inner CV, Ridge/RF/Extra Trees comparison, held-out importance and error profile |
| Integrated dashboard | V3 integrated | Refined navy / muted teal / warm gold; in-dashboard evidence, methods, QA, data explorer, CSV/PDF export |
| Live prediction interface | Integrated | `dashboard/index.html` + localhost-only `scripts/dashboard_server.py` using `g3_model_selection_pipeline.joblib` |
| Integrated report and notebooks | Integrated | `reports/FINAL_RESULTS.md`, `notebooks/`, member notebooks |
| Animated presentation prompt | Prepared | `presentation/ANIMATED_PRESENTATION_PROMPT.md` |

## Current ML headline

Nested model selection: MAE 3.069 ± 0.204, RMSE 3.977 ± 0.244, R² 0.229 ± 0.097. Mean baseline: MAE 3.434 ± 0.376. Random Forest was selected in all five outer folds. Error is materially higher for observed grade 0 and 15–20 groups; no external validation is available.

## Not yet completed

1. If the course rubric explicitly mandates SPSS output, obtain instructor acceptance of the documented Python substitution before submission.
2. Individual member review and confirmation of actual speaking contributions.
3. Final slide-deck creation and rehearsal. The deck itself has not been generated yet; the folder-to-presentation prompt is ready.
4. Final approval of team names, presenter order, and any required student IDs.

The task tracker uses **Under Review** rather than Completed until the team confirms the work and responsibilities.
