# Changelog — Improved Project Package

## 2026-12-22 — Integrated Python-first revision

- Audited the supplied ZIP and verified the raw and prepared mathematics datasets.
- Removed the bundled virtual environment, Git internals, Jamovi `.omv` artifacts, notebook caches, and temporary files from the shareable package.
- Made Python the computational source of truth; retained existing Excel workbooks as supplementary review files.
- Added reproducible data-quality checks, complete G3 descriptives, absences correlation, gender comparison with family-wise Holm correction, previous-failures post-hoc analysis, and multiple regression with HC3 robust inference.
- Added regression diagnostics, effect sizes, confidence intervals, and a consolidated results report.
- Added an exploratory Random Forest ML extension with repeated cross-validation, a no-gender primary model, permutation importance, a saved model artifact, and a model card.
- Added an amCharts 5.25.4 interactive dashboard fed by Python-generated JSON.
- Added an integrated analysis notebook, a machine-learning notebook, and focused member notebooks.
- Corrected inconsistent project documentation and stale task-tracker statuses.
- Added a folder-to-presentation prompt for a later animated PowerPoint workflow.

## 2026-12-23 — SPSS replaced by Python

- Adopted Python as the sole active statistical-computing environment instead of SPSS; Jamovi is also excluded from the active workflow.
- Documented the Python stack and its responsibilities across the project, dashboard, and presentation instructions.
- Moved the unused original `.sps` starter templates to `archive/legacy_spss_templates/` for traceability; no SPSS output is claimed.
- Kept the course-rubric caveat explicit: instructor acceptance is still required only if the rubric mandates SPSS output by name.

## Remaining external review

- Each team member must review the integrated analysis and confirm their actual speaking contribution before the task tracker is marked final.

## Dashboard V2 — Neon Navy & Gold

- Reworked the dashboard visual system with deep navy surfaces, neon-cyan chart accents, and metallic-gold highlights.
- Added live global filters for school, gender, home area, study-time category, previous failures, age range, and maximum absences. Filtered KPIs and descriptive charts update from the 395 row-level records.
- Kept inferential p-values, regression results, and cross-validation metrics explicitly tied to the full sample.
- Added a Random Forest Prediction Lab backed by the saved scikit-learn model through a localhost-only Python API (`scripts/dashboard_server.py`).
- Added a cross-validation scorecard with MAE, RMSE, R² and fold-wise standard deviations.
- Updated dashboard documentation and Windows launch instructions.


## Integrated Dashboard V3 and model-validation upgrade

- Replaced the high-saturation neon styling with a calmer navy, muted teal and warm-gold palette.
- Consolidated inferential test tables, Holm corrections, Dunn post-hoc results, regression coefficients/HC3 diagnostics, data-quality checks, methodology, full variable dictionary, references and record-level exploration inside one dashboard.
- Added school-support and paid-class filters, all-field search, record detail, filtered CSV export and print-to-PDF.
- Added nested 5-fold outer / 3-fold inner model selection across Ridge, Random Forest and Extra Trees.
- Added held-out permutation importance, outer-fold stability, and error-by-grade-band analysis.
- The final prediction API now loads `models/g3_model_selection_pipeline.joblib`.
- Updated final results, model card, methodology, quick-start instructions and presentation prompt to the repeated-CV evidence and nested sensitivity checks.
