# Mohammed — Data Preparation, Audit, and Research Setup

data/mohammed-preparation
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
- [x] Save the latest corrected Jamovi project after the recent Variable Type / Measure Type changes.
- [x] Record and confirm the approved dataset version/date.
- [x] Confirm that the approved prepared dataset has been shared with all team members.
- [x] Complete Pull Request review and merge coordination.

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

## Your Workspace

Upload all your project work inside:

`01_Mohammed_Data_Preparation/`

Keep the shared `main` branch clean. Work on your assigned branch and submit a Pull Request for review before merging.

## Assigned Work

- [x] Download and preserve the original `student-mat.csv` dataset.
- [x] Create the processed dataset `student_math_clean.csv`.
- [x] Prepare the Data Audit and Variable Data Dictionary.
- [x] Complete and document all data-quality checks.
- [x] Prepare the Sample Profile using descriptive statistics.
- [x] Conduct statistical analysis using Jamovi.
- [x] Export and organize the final statistical tables and figures.
- [x] Share one approved dataset version with all team members.
- [x] Coordinate Pull Request reviews and merges as team lead.

## Required Deliverables

- Raw and processed dataset references.
- Data Audit.
- Data Dictionary.
- Sample Profile.
- Python data preparation notebook.
- Editable Excel audit workbook.
- Jamovi statistical analysis project (`.omv`).
- Final statistical tables and figures.
- Results interpretation and statistical reporting.

## Project Folder Structure

```text
01_Mohammed_Data_Preparation/
│
├── excel/
│   └── Mohammed_Data_Audit.xlsx
│
├── jamovi/
│   └── Mohammed_Data_Audit.omv
│
├── python/
│   └── data_audit.ipynb
│
├── results/
│   ├── tables/
│   └── figures/
│       ├── age_distribution.png
│       ├── gender_distribution.png
│       └── school_distribution.png
│
└── report/
    ├── DATA_DICTIONARY.md
    ├── RESULTS.md
    └── SAMPLE_PROFILE.md
```

## Dataset References

The original and processed datasets must remain clearly identifiable:

- Raw dataset: `data/raw/student-mat.csv`
- Processed dataset: `data/processed/student_math_clean.csv`

Preserve the original dataset without modifications. Document every cleaning and transformation step applied to the processed dataset.

## Statistical Analysis — Jamovi

Use Jamovi as the primary graphical statistical analysis tool.

Required analysis outputs:

1. Descriptive statistics.
2. Frequency distributions.
3. Histograms and bar charts.
4. Boxplots and normality assessment.
5. Cross-tabulations and contingency tables.
6. Chi-square tests of association.
7. Appropriate association measures (Phi and Cramér's V).
8. Additional relationship tests when justified by the research questions and variable types.

Save the complete Jamovi project as:

`jamovi/Mohammed_Data_Audit.omv`

Export the final tables and figures into the corresponding results folders.

**Note:** SPSS syntax and `.spv` output are not required for this revised workflow. Jamovi replaces SPSS.

## Results Reporting

Copy:

`../../docs/templates/RESULTS_TEMPLATE.md`

into the `report/` folder and complete it using actual statistical results.

The final report must include:

- Data preparation methodology.
- Data-quality findings.
- Sample characteristics.
- Descriptive statistical results.
- Statistical tests and their significance levels.
- Effect sizes where applicable.
- Clear interpretation of findings.

Do not invent, estimate, or report unverified statistical results.

## GitHub Workflow

1. Commit all project changes to your assigned branch.
2. Push the branch to GitHub.
3. Open or update the Pull Request.
4. Review all changed files.
5. Resolve any issues before merging.
6. Ensure the approved deliverables are available to all team members.

**Final objective:** Deliver a reproducible, documented, and statistically validated data-preparation and analysis workflow using Python, Excel, and Jamovi.
 main
