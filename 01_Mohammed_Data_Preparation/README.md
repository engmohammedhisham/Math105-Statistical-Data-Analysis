# Mohammed — Data Preparation, Audit, and Research Setup

## Your Workspace

Upload all your project work inside:

`01_Mohammed_Data_Preparation/`

Keep the shared `main` branch clean. Work on your assigned branch and submit a Pull Request for review before merging.

## Assigned Work

- [x] Download and preserve the original `student-mat.csv` dataset.
- [x] Create the processed dataset `student_math_clean.csv`.
- [x] Prepare the Data Audit and Variable Data Dictionary.
- [ ] Complete and document all data-quality checks.
- [ ] Prepare the Sample Profile using descriptive statistics.
- [ ] Conduct statistical analysis using Jamovi.
- [ ] Export and organize the final statistical tables and figures.
- [ ] Share one approved dataset version with all team members.
- [ ] Coordinate Pull Request reviews and merges as team lead.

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
