# Mohammed — Data Preparation and Quality Audit

## Scope
Prepare and validate the UCI Student Performance mathematics dataset. Use `student-mat.csv` only; preserve the raw file unchanged.

## Verified deliverables
- Raw dataset: `data/raw/student-mat.csv` (395 × 33).
- Prepared dataset: `data/processed/student_math_clean.csv` (395 × 34).
- Added `row_id` (sequential project row number) and renamed `sex` to `gender`.
- No missing values, no exact duplicate records, no row removals, and no imputation.
- All documented range checks pass.
- IQR screening flags are documented; no flagged observations were deleted.
- Data dictionary and sample profile are in `report/`.
- Consolidated audit tables and figures are in the root `results/` folders.

## Active workflow
Python is the source of truth. Run `py scripts/run_project.py` from the project root to regenerate the integrated audit and analysis outputs. The detailed tool decision is in `docs/TOOL_ARCHITECTURE.md`.

Python replaces SPSS in the active workflow. SPSS/Jamovi are not used; existing Excel workbooks are retained as supplementary review files. Unused SPSS starter syntax is archived under `archive/legacy_spss_templates/`.

## Important note
The project files cannot verify GitHub branch/PR status or each member's actual contribution. Confirm those separately before marking the team tracker final.
