# Software Decision Record — Python Replaces SPSS

**Decision date:** 23 December 2026  
**Project:** Math 105 — Statistical Data Analysis  
**Status:** Adopted for the active technical implementation

## Decision

Python is the sole statistical-computing environment for this project and replaces SPSS in the active workflow. Jamovi is also excluded. The project does not claim to have run SPSS or to have generated SPSS output.

## Responsibilities

| Layer | Selected tool | Responsibility |
|---|---|---|
| Data preparation and validation | Python, pandas, NumPy | Cleaning, transformations, data-quality checks |
| Descriptive and inferential statistics | SciPy, statsmodels | Summaries, hypothesis tests, effect sizes, confidence intervals |
| Regression and diagnostics | statsmodels | OLS, HC3 robust inference, residual diagnostics, VIF |
| Machine learning | scikit-learn | Nested cross-validation, model selection, evaluation, saved prediction pipeline |
| Static figures | Matplotlib | Report-ready charts |
| Interactive dashboard | amCharts 5 | Browser-side visualization and interactions |
| Supplementary review | Existing Excel workbooks | Manual review only; not the source of truth |

## Reproducibility

From the project root, use:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py scripts/run_project.py
py scripts/dashboard_server.py
```

The included analytical outputs were generated in the recorded environment in `environment.json` (Python 3.13.5 and the listed package versions). Python 3.13.6 is within the project's Python 3.13 target line; rerun the pipeline locally if the instructor requires outputs generated on the exact presentation machine.

## Legacy SPSS files

The original `.sps` starter templates are preserved under `archive/legacy_spss_templates/` for traceability. They were not executed and are not part of the active workflow.

## Course-rubric caveat

This is the project's technical software decision. If the official course rubric explicitly requires SPSS output by name, the team must obtain instructor acceptance of the Python substitution before submission. Do not state or imply that SPSS was used.
