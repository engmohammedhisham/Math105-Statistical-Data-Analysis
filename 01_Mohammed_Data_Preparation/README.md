# Mohammed — Data Preparation, Audit, and Research Setup

## Workspace and Git workflow

Keep all member-specific work inside `01_Mohammed_Data_Preparation/`.

- Work on your assigned feature branch.
- Do not commit directly to the shared `main` branch.
- Push changes to your branch and open or update a Pull Request.
- Review the changed files before merging.

## Project scope

This workspace documents the preparation and quality audit of the UCI Student Performance **mathematics** dataset. The original mathematics file is used; do not merge it with `student-por.csv`.

### Dataset references

The datasets are stored at the repository root, outside this member folder:

- Raw source: `data/raw/student-mat.csv`
- Prepared dataset: `data/processed/student_math_clean.csv`

The raw file must remain unchanged. The prepared file is a separate working copy. The documented preparation adds `row_id` and renames `sex` to `gender`; it does not remove student records.

## Assigned work and current status

- [x] Preserve the original mathematics dataset separately.
- [x] Create the prepared `student_math_clean.csv` working dataset.
- [x] Prepare the Python data-audit notebook.
- [x] Prepare the Excel audit workbook.
- [x] Prepare the Data Dictionary.
- [x] Prepare the descriptive Sample Profile.
- [x] Document missing-value, duplicate, range, and IQR outlier checks.
- [x] Generate the age, gender, and school figures.
- [x] Export the audit tables to `results/tables/`.
- [ ] Save the latest corrected Jamovi project after the recent Variable Type / Measure Type changes.
- [ ] Record and confirm the approved dataset version/date.
- [ ] Confirm that the approved prepared dataset has been shared with all team members.
- [ ] Complete Pull Request review and merge coordination.

Checkboxes reflect the evidence available in the supplied project folder and audit workbook. Repository-level dataset paths and team-sharing / PR status must be checked in the repository.

## Folder structure

```text
01_Mohammed_Data_Preparation/
├── excel/
│   └── Mohammed_Data_Audit.xlsx
├── jamovi/
│   └── Mohammed_Data_Audit.omv
├── python/
│   └── data_audit.ipynb
├── report/
│   ├── DATA_DICTIONARY.md
│   ├── RESULTS.md
│   └── SAMPLE_PROFILE.md
└── results/
    ├── figures/
    │   ├── age_distribution.png
    │   ├── gender_distribution.png
    │   └── school_distribution.png
    └── tables/
        ├── age_summary.csv
        ├── audit tables...
        └── sample_profile.csv
```

## Tools and reproducibility

- **Python / Jupyter Notebook:** data preparation, validation, audit calculations, and figure generation.
- **Excel:** editable audit workbook and review tables.
- **Jamovi:** interactive statistical exploration and supplementary analysis project (`.omv`).

The Jamovi project should be saved at `jamovi/Mohammed_Data_Audit.omv`. After changing variable measurement levels or analysis settings, save the project again and verify that the file timestamp / contents reflect the latest version.

**SPSS note:** The current folder uses Jamovi and does not contain SPSS syntax (`.sps`) or SPSS output (`.spv`). If the course rubric explicitly requires SPSS, confirm with the instructor or team that Jamovi is accepted as an alternative before marking that requirement as formally satisfied.

## Results reporting

- `report/RESULTS.md` documents the data-preparation and quality-audit findings.
- `report/SAMPLE_PROFILE.md` summarizes the verified sample characteristics.
- `report/DATA_DICTIONARY.md` documents the dataset variables and coding.
- `results/tables/` contains editable CSV exports of the audit tables.
- `results/figures/` contains the generated charts.

Do not add inferential findings to the data-audit report unless they have been checked against the final saved Jamovi project and exported output. Keep exploratory Jamovi analyses clearly distinguished from the core data-preparation audit.

## Dataset source

UCI Machine Learning Repository — Student Performance Dataset:
https://archive.ics.uci.edu/dataset/320/student-performance

Cortez, P., & Silva, A. (2008). Using data mining to predict secondary school student performance.
