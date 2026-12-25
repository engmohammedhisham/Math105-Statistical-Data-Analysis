# Integrated Math 105 Dashboard

## Run

From the project root, after installing requirements and rebuilding the outputs:

```powershell
py scripts/run_project.py
py scripts/dashboard_server.py
```

Open `http://127.0.0.1:8000/dashboard/`. The server binds to `127.0.0.1` only. Keep the terminal open. The amCharts 5.25.4 library is loaded from the official CDN, so interactive charts require an internet connection.

## In-dashboard sections

- Overview, global filters and descriptive charts.
- Primary hypotheses, raw and Holm-adjusted p-values, sensitivity tests and Dunn–Holm post-hoc comparisons.
- OLS coefficients with HC3 intervals, diagnostics and VIF.
- Nested-CV model comparison, model-selection stability, held-out error profile and permutation importance.
- Live prediction lab connected to the saved Python pipeline.
- Data-quality checks, methods, full variable dictionary, references and limitations.
- Searchable row-level explorer, full-record detail, filtered CSV export and print-to-PDF.

## Filter scope

Global filters update descriptive KPIs, descriptive charts and the student explorer. Inferential p-values, regression results and nested-CV metrics remain full-sample results and do not change under filtering.

## Prediction API

- `GET /api/health` returns model status, model name and nested-CV validation MAE.
- `POST /api/predict` accepts exactly `age`, `absences`, `studytime`, `failures`, `schoolsup`, and `paid`.
- The server loads `models/g3_model_selection_pipeline.joblib`; the final fitted model is selected using inner CV and refitted on all 395 records for the academic demo.
- The nested outer-fold metrics are the performance evidence; the full-data fit is not used to claim validation performance.

## Intended use

Academic demonstration only. The dataset has 395 records from two Portuguese schools in 2005–2006, no independent external validation is available, and feature timing is not sufficiently documented to call this an early-warning model. The model is not suitable for individual student assessment or high-stakes decisions.
