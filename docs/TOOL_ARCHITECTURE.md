# Tool Architecture — Python + amCharts 5

## Decision

The active statistical workflow uses **Python instead of SPSS**. SPSS and Jamovi are not used in the active workflow.

- **Python** is the single source of truth for data validation, descriptive statistics, hypothesis tests, confidence intervals, effect sizes, regression, diagnostics, machine learning, and exports.
- **pandas / NumPy / SciPy / statsmodels / scikit-learn** provide the analysis and modeling layer.
- **Matplotlib** creates publication-ready static figures for reports and slides.
- **amCharts 5** is the browser visualization layer for the interactive dashboard. It is a JavaScript/TypeScript charting library, not a Python package. Python generates the reviewed JSON payload; amCharts renders it interactively.
- Existing Excel workbooks are retained as supplementary review artifacts. They are not the computational source of truth.

## Data flow

```text
data/raw/student-mat.csv
          |
          v
data/processed/student_math_clean.csv
          |
          v
Python pipeline (src/analysis_pipeline.py)
  |       |         |          |
  |       |         |          +--> scikit-learn ML evaluation + saved model
  |       |         +-------------> statsmodels OLS + HC3 diagnostics
  |       +-----------------------> SciPy hypothesis tests + effect sizes
  +-------------------------------> audit + descriptive statistics
          |
          +--> results/tables/*.csv
          +--> results/figures/*.png
          +--> dashboard/data.json
                         |
                         v
                  amCharts 5 dashboard
```

## Why this is better

1. One reproducible code path replaces separate GUI-only calculations.
2. The same checked outputs feed the report, dashboard, and presentation.
3. The dashboard is interactive without moving statistical calculations into JavaScript.
4. The machine-learning model is a separate exploratory extension, not a replacement for inferential statistics.
5. Python replaces SPSS/Jamovi in the active workflow; the complete analysis is rerunnable from the Python pipeline.

## Important course-rubric caveat

The project decision is to use **Python instead of SPSS** for the active statistical workflow. Python performs all statistical calculations, regression, diagnostics, machine-learning evaluation, and reproducible exports; amCharts 5 renders the interactive dashboard. Existing Excel workbooks remain supplementary review artifacts. Original `.sps` starter templates have been moved to `archive/legacy_spss_templates/` for traceability only; they have not been executed and no SPSS output is claimed. This is a technical project decision, not proof of instructor approval: if the course rubric explicitly mandates SPSS output, obtain acceptance of the Python substitution before submission.

## Interactive dashboard filters and live prediction

- The pipeline exports all 33 original mathematics variables plus the generated `row_id` into `dashboard/data.json` for the in-dashboard explorer, record details and filtered CSV export.
- The browser applies these filters only to descriptive KPIs and charts. Full-sample hypothesis-test p-values, regression coefficients, and cross-validation metrics remain fixed and are labeled as full-sample results.
- `scripts/dashboard_server.py` serves the dashboard on `127.0.0.1` and exposes local `/api/health` and `/api/predict` endpoints. It loads the final nested-CV-selected scikit-learn pipeline from `models/g3_model_selection_pipeline.joblib`; predictions are computed in Python, not approximated in JavaScript.
- The prediction API is bound to localhost only and is intended for academic demonstrations.
