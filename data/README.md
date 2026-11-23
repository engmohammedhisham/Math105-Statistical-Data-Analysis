# Data Folder

This folder contains the source dataset and the single approved processed dataset used by the whole team.

## 1. Dataset source
- Official source: https://archive.ics.uci.edu/dataset/320/student+performance
- Dataset citation: Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T
- The UCI repository provides separate files for mathematics (`student-mat.csv`) and Portuguese language (`student-por.csv`).
- **This project uses `student-mat.csv` only. Do not merge it with `student-por.csv`.**
- The original CSV uses a semicolon (`;`) as the field delimiter.

## 2. Required folder structure

```text
data/
├── raw/
│   └── student-mat.csv
├── processed/
│   └── student_math_clean.csv
└── README.md
```

## 3. Responsibilities
1. Mohammed downloads and places the untouched `student-mat.csv` in `raw/`.
2. Mohammed checks the import delimiter, dimensions, variable names, data types, missing values, duplicate rows, category coding, and valid ranges.
3. Mohammed documents all cleaning decisions in the Data Audit.
4. Mohammed creates `processed/student_math_clean.csv` only after the audit.
5. All other members use this one approved processed file. Do not create personal alternative cleaned datasets.

## 4. Data-handling rules
- Never edit or overwrite the raw source file.
- Do not delete rows, outliers, or duplicate-looking records automatically. Review and document the reason first.
- Verify the actual row and column counts after importing the local file; do not assume that the full UCI collection's metadata counts describe the mathematics file alone.
- The UCI repository reports no missing values in its dataset metadata, but the team must still check the downloaded file and document the observed result.
- Preserve original variable names unless a documented transformation is necessary.
- If a sequential `row_id` is added for internal tracking, state clearly that it is a project-generated row number, not an original student identifier.
- Record the approved processed filename and date in the Data Audit.
- Keep the dataset attribution in the final report and repository references.

## 5. Required documentation
Mohammed must provide:
- Data Audit: import checks, dimensions, missing values, duplicate checks, range checks, and cleaning decisions.
- Data Dictionary: variable meaning, coding, data type, and measurement level for variables used in the project.
- Sample Profile: actual sample size and relevant descriptive information.
- Approved processed dataset: `student_math_clean.csv`.

## 6. Team rule
No member should begin final analysis until Mohammed confirms that `student_math_clean.csv` is the approved version. If the approved dataset changes, Mohammed must notify the team and record the change.
