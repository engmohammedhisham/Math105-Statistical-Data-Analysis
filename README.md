# Math 105 — Statistical Data Analysis

**Group 1 | Fall 2026**

## Project

**Factors Associated with Mathematics Achievement among Secondary School Students: A Statistical Analysis of the UCI Student Performance Dataset**

This project studies selected study-habit and student-background factors associated with the final mathematics grade (`G3`) in the UCI Student Performance mathematics dataset.

## Data scope

- Source: UCI Student Performance dataset.
- File used: `student-mat.csv` only.
- Sample in the supplied file: 395 records and 33 original variables.
- Prepared file: `data/processed/student_math_clean.csv` (395 × 34; adds `row_id`, renames `sex` to `gender`).
- Do not merge `student-por.csv`.
- The original raw file is preserved unchanged.
- No records were removed or imputed. Potential outliers were screened and retained.

## Technology architecture

**Python is the project's sole statistical-computing environment and the source of truth for all analysis and machine learning. SPSS and Jamovi are not used in the active workflow.**

- pandas / NumPy: data handling and numerical computation.
- SciPy: statistical tests and bootstrap procedures.
- statsmodels: OLS regression, HC3 robust inference, and diagnostics.
- scikit-learn: nested-CV model selection and a local prediction API.
- Matplotlib: static, presentation-ready figures.
- amCharts 5: interactive browser dashboard. Python prepares the data; amCharts renders the charts. amCharts is JavaScript, not a Python package.
- Existing Excel workbooks are retained as supplementary evidence; they are not the source of truth for the new integrated pipeline.

See `docs/TOOL_ARCHITECTURE.md`, `docs/METHODOLOGY_DECISIONS.md`, and `docs/SOFTWARE_DECISION.md`.

## Run the full project

1. Use Python 3.13 or a compatible environment.
2. Install the pinned dependencies:

   ```bash
   py -m pip install -r requirements.txt
   ```

3. From the project root, run:

   ```bash
   py scripts/run_project.py
   ```

This regenerates the audit tables, statistical results, figures, model artifact, dashboard JSON, and self-contained dashboard HTML.

4. Start the integrated dashboard and local prediction API from the project root:

   ```bash
   py scripts/dashboard_server.py
   ```

   On Windows, `py scripts/dashboard_server.py` is also supported, or double-click `START_DASHBOARD.bat`. Then open `http://127.0.0.1:8000/dashboard/` and keep the terminal window open. Use this server instead of `py -m http.server` when you want the live model prediction form. The global filters update descriptive KPIs, charts and the row explorer; full-sample p-values, regression results and nested-CV metrics remain unchanged. The dashboard also includes the full test tables, regression diagnostics, model-selection stability, out-of-fold error profile, data-quality checks, variable dictionary, sources, and CSV / PDF export. The interactive charts load amCharts 5.25.4 from the official CDN, so an internet connection is required. Static PNG figures remain available offline in `results/figures/`.

## Main deliverables

| Area | Location |
|---|---|
| Integrated Python pipeline | `src/analysis_pipeline.py` |
| One-command runner | `scripts/run_project.py` |
| Integrated analysis notebook | `notebooks/Integrated_Analysis.ipynb` |
| Machine-learning notebook | `08_ML_Extension/python/ML_Model_Evaluation.ipynb` |
| Statistical result tables | `results/tables/` |
| Static figures | `results/figures/` |
| Interactive amCharts dashboard | `dashboard/index.html` |
| Local dashboard + prediction API | `scripts/dashboard_server.py` |
| Nested-CV model selection | `src/advanced_ml.py` |
| Trained demonstration model | `models/g3_model_selection_pipeline.joblib` |
| Model limitations and intended use | `models/MODEL_CARD.md` |
| Integrated findings | `reports/FINAL_RESULTS.md` |
| Project quality review | `reports/PROJECT_QA.md` |
| Environment versions | `environment.json` |
| Superseded intermediate files | `archive/legacy_intermediate_outputs/` |

## Main analytical questions

1. What does the distribution of final mathematics grade (`G3`) look like?
2. Do grades differ across weekly study-time categories?
3. Is the number of absences associated with G3?
4. Does G3 differ between the F and M groups recorded in the dataset?
5. Does G3 differ across previous-failures categories?
6. Which selected factors are associated with G3 when considered together?
7. Can a small machine-learning model predict G3 better than a mean-only baseline?

## Statistical safeguards

- `studytime` is categorical; its numeric codes are not exact hours.
- `failures` is treated as categorical in group comparisons and regression.
- `G1` and `G2` are excluded from the primary explanatory regression and the ML model.
- Effect sizes and confidence intervals accompany p-values where appropriate.
- Holm adjustment is reported for the four pre-specified bivariate tests.
- The dataset is observational. Findings describe associations, not causes.
- The ML model is exploratory and is not intended for decisions about individual students.

## Course presentation

The assignment brief specifies eight required sections: Title Slide, Delegation of Responsibilities, Research Question, Background Information, Methodology, Results, Discussion, and References. The suggested deck uses approximately 12 slides, a 15-minute presentation, and 5 minutes for Q&A. The team has seven presenters. The stated deadline in the Master Plan is December 30, 2026, 11:59 PM.

## Important course-rubric note

The project has adopted Python instead of SPSS for the active statistical workflow. Python performs data preparation, descriptive and inferential statistics, regression, diagnostics, machine learning, and reproducible exports. amCharts 5 is used only for interactive visualization; existing Excel workbooks are supplementary review files. Original SPSS starter syntax files are preserved in `archive/legacy_spss_templates/` for traceability only; they were not executed and are not part of the active workflow. If the course rubric explicitly mandates SPSS output, instructor acceptance of this substitution is still required before submission. Do not claim SPSS was used.

## Source

Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T

Cortez, P., & Silva, A. (2008). Using data mining to predict secondary school student performance. *Proceedings of the 5th Annual Future Business Technology Conference*.
