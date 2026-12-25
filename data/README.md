# Data Files

## Source
`raw/student-mat.csv` is the UCI Student Performance mathematics file. It uses semicolon-separated values.

## Prepared data
`processed/student_math_clean.csv` is the working copy used by the analysis pipeline:
- 395 records.
- 34 columns.
- Original `sex` field renamed to `gender`.
- Sequential `row_id` added for row-level tracking only.
- Raw source file preserved unchanged.
- No records removed, no missing-value imputation performed.

## Observed ranges and quality
- `G3`: 0–20.
- `studytime`: categories 1–4.
- `gender`: F or M.
- `absences`: observed range 0–75 in the supplied mathematics file.
- No missing values and no exact duplicate rows in the supplied files.
- Potential IQR outliers are screened and retained unless a documented data error is found.

## Reproducible workflow
Run `py scripts/run_project.py` from the project root. Python replaces SPSS as the sole active statistical-computing environment; Jamovi is not used. See `docs/TOOL_ARCHITECTURE.md`.
