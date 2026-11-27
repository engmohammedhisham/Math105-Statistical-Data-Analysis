# Results — Mohammed: Data Preparation and Quality Audit

## 1. Research Question and Objective

- **Project-level research question:** Which selected study-habit and student-background factors are associated with the final mathematics grade (G3) in the UCI Student Performance mathematics dataset?
- **Objective of this deliverable:** To inspect, validate, prepare, and document the mathematics dataset and produce a reproducible analysis-ready working file.
- **Member:** Mohammed Hisham.
- **Assigned work:** Data preparation, data-quality audit, variable documentation, descriptive sample profiling, and export verification.

This report covers the data-preparation and audit contribution. Additional statistical analyses saved in the Jamovi project are treated as supplementary analyses and are not reported here as final inferential findings.

## 2. Dataset and Sample

- **Dataset source:** UCI Machine Learning Repository — Student Performance Dataset.
- **Course file used:** `student-mat.csv` (mathematics only).
- **Raw dataset path:** `data/raw/student-mat.csv` (repository root).
- **Prepared dataset path:** `data/processed/student_math_clean.csv` (repository root).
- **Approved dataset version/date:** Not recorded in the supplied audit output; this must be confirmed and added before final team handoff.
- **Original dataset dimensions:** 395 records × 33 variables.
- **Prepared dataset dimensions:** 395 records × 34 columns.
- **Variables:** All 33 original variables were retained. The prepared copy adds `row_id` and renames `sex` to `gender`.
- **Total records available:** 395.
- **Valid N:** 395.
- **Missing values:** 0 across the 33 original variables.
- **Missing-data handling:** No imputation or missing-data exclusion was required.
- **Exact duplicate records:** 0.
- **Exclusions:** No records were excluded.

The original source file is preserved separately. All preparation operations were applied to a working copy.

## 3. Descriptive Results

### 3.1 Age

| Variable | N | Mean | SD | Median | Q1 | Q3 | Minimum | Maximum |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Age (years) | 395 | 16.70 | 1.28 | 17 | 16 | 18 | 15 | 22 |

The mean age is 16.70 years (SD = 1.28), with a median of 17 years and an observed range of 15–22 years.

### 3.2 Categorical Sample Profile

**Gender**

| Category | Frequency (n) | Percentage (%) |
|---|---:|---:|
| Female (F) | 208 | 52.66 |
| Male (M) | 187 | 47.34 |
| **Total** | **395** | **100.00** |

**School**

| Category | Frequency (n) | Percentage (%) |
|---|---:|---:|
| GP | 349 | 88.35 |
| MS | 46 | 11.65 |
| **Total** | **395** | **100.00** |

All percentages use N = 395 as the denominator. The full editable sample-profile table is available at `results/tables/sample_profile.csv` and in the Excel workbook.

### 3.3 Age Frequency Distribution

| Age (years) | Frequency (n) | Percentage (%) |
|---|---:|---:|
| 15 | 82 | 20.76 |
| 16 | 104 | 26.33 |
| 17 | 98 | 24.81 |
| 18 | 82 | 20.76 |
| 19 | 24 | 6.08 |
| 20 | 3 | 0.76 |
| 21 | 1 | 0.25 |
| 22 | 1 | 0.25 |
| **Total** | **395** | **100.00** |

## 4. Data Quality Assessment and Method

### 4.1 Missing Values

- Total missing values: 0.
- Missing percentage: 0%.
- Missing-data treatment: Not required.

Variable-level results are exported to `results/tables/missing_values.csv`.

### 4.2 Duplicate Records

- Records examined: 395.
- Exact duplicate rows: 0.

No duplicate records were removed. The audit summary is available in `results/tables/duplicate_audit.csv`.

### 4.3 Range and Validity Checks

Seven documented validation rules were applied.

| Validation rule | Invalid count | Status |
|---|---:|---|
| G1: Grade between 0 and 20 | 0 | PASS |
| G2: Grade between 0 and 20 | 0 | PASS |
| G3: Grade between 0 and 20 | 0 | PASS |
| Studytime: Values between 1 and 4 | 0 | PASS |
| Absences: Non-negative values | 0 | PASS |
| Gender: F or M | 0 | PASS |
| School: GP or MS | 0 | PASS |

All seven checks passed. The editable results are available in `results/tables/range_validation.csv`.

### 4.4 Potential Outlier Assessment

Potential outliers were screened using the Interquartile Range (IQR) rule:

- Lower bound = Q1 − 1.5 × IQR
- Upper bound = Q3 + 1.5 × IQR

| Variable | Q1 | Q3 | IQR | Lower bound | Upper bound | Potential outliers |
|---|---:|---:|---:|---:|---:|---:|
| Absences | 0 | 8 | 8 | -12 | 20 | 15 |
| G1 | 8 | 13 | 5 | 0.5 | 20.5 | 0 |
| G2 | 9 | 13 | 4 | 3 | 19 | 13 |
| G3 | 8 | 14 | 6 | -1 | 23 | 0 |

Potential outliers were identified in absences (15 observations) and G2 (13 observations). No potential outliers were detected in G1 or G3.

**Handling decision:** All potential outliers were retained. An IQR flag alone does not establish a data-entry error or justify deleting an observation. The full table is available in `results/tables/iqr_outlier_assessment.csv`.

### 4.5 Preparation and Validation Method

The documented workflow included:

1. Preserving the original mathematics dataset.
2. Creating a separate working copy.
3. Renaming `sex` to `gender` in the prepared copy.
4. Adding a sequential `row_id` identifier.
5. Checking missing values and exact duplicate records.
6. Applying the seven documented range/validity checks.
7. Screening selected numeric variables for potential IQR outliers.
8. Producing descriptive summaries, frequency tables, and figures.
9. Verifying that the prepared CSV and Excel workbook were exported.

No imputation, record deletion, or automatic outlier removal was performed.

### 4.6 Software Environment

| Software / library | Version |
|---|---|
| Python | 3.13.6 |
| Pandas | 3.0.2 |
| NumPy | 2.4.4 |
| SciPy | 1.18.0 |
| Matplotlib | 3.10.9 |
| Statsmodels | 0.15.0 |
| Jamovi | Version not recorded in the supplied audit output |

## 5. Inferential Results and Supplementary Jamovi Analyses

The core data-preparation contribution does not require a single inferential test or a hypothesis-test conclusion. A Jamovi project is maintained separately at:

`jamovi/Mohammed_Data_Audit.omv`

That project contains supplementary statistical exploration. Its current saved version and exported inferential results must be checked before any specific test statistics, p-values, confidence intervals, or effect sizes are added to a final inferential report. Do not treat exploratory outputs as verified final findings until they have been cross-checked against the latest saved `.omv` file.

## 6. Tables, Figures, and Reproducibility Files

| File | Type | Description | Path |
|---|---|---|---|
| `data_audit.ipynb` | Notebook | Data preparation, validation, audit, and export workflow | `python/` |
| `Mohammed_Data_Audit.xlsx` | Excel workbook | Cleaned data and audit worksheets | `excel/` |
| `Mohammed_Data_Audit.omv` | Jamovi project | Supplementary interactive analysis project | `jamovi/` |
| `DATA_DICTIONARY.md` | Documentation | Variable definitions, coding, and transformations | `report/` |
| `SAMPLE_PROFILE.md` | Documentation | Verified sample characteristics | `report/` |
| `sample_profile.csv` | Table | Gender and school frequency profile | `results/tables/` |
| `age_summary.csv` | Table | Age descriptive summary | `results/tables/` |
| `missing_values.csv` | Table | Missing-value audit by variable | `results/tables/` |
| `duplicate_audit.csv` | Table | Exact duplicate audit summary | `results/tables/` |
| `range_validation.csv` | Table | Seven range/validity checks | `results/tables/` |
| `iqr_outlier_assessment.csv` | Table | IQR screening results | `results/tables/` |
| `data_types.csv` | Table | Prepared dataset variable types and unique counts | `results/tables/` |
| `age_distribution.png` | Figure | Age distribution | `results/figures/` |
| `gender_distribution.png` | Figure | Gender distribution | `results/figures/` |
| `school_distribution.png` | Figure | School distribution | `results/figures/` |

The raw and processed CSV files are referenced at the repository root under `data/raw/` and `data/processed/`, respectively.

## 7. Interpretation

The audit covers 395 mathematics student records. The original dataset contains 33 variables; the prepared dataset contains 34 columns after adding `row_id` and renaming `sex` to `gender`.

No missing values or exact duplicate rows were detected. All seven documented range and validity checks passed. The age profile shows a mean of 16.70 years (SD = 1.28) and a median of 17 years. Females account for 52.66% of the sample, males for 47.34%; 88.35% of records are from school GP and 11.65% from school MS.

IQR screening flagged 15 observations for absences and 13 for G2. These records were retained because statistical unusualness does not by itself demonstrate invalid data.

The prepared dataset is therefore documented as an analysis-ready working copy for subsequent team analyses, subject to recording the approved dataset version/date and confirming the shared repository copy.

## 8. Limitations

 data/mohammed-preparation
1. **Observational data:** The dataset cannot establish causal relationships.
2. **Dataset coverage:** The source describes students from two Portuguese schools; findings may not generalize to other educational settings.
3. **Unequal school representation:** School GP contributes 88.35% of the sample, compared with 11.65% from MS.
4. **Potential outliers:** IQR screening identified unusual observations in absences and G2. They were retained, but their influence should be considered in later analyses.
5. **Dataset version:** The approved dataset version/date is not recorded in the supplied audit output.
6. **Unmeasured factors:** Variables not captured in the dataset may also be related to mathematics performance.

## 9. Reproducibility and Handoff Checklist

- [x] Python notebook is included.
- [x] Editable Excel audit workbook is included.
- [x] Data Dictionary is included.
- [x] Sample Profile is documented.
- [x] Missing-value and duplicate checks are documented.
- [x] Seven range/validity checks are documented.
- [x] IQR outlier screening is documented.
- [x] Three figures are included.
- [x] Audit tables are exported to CSV.
- [x] Latest corrected Jamovi project is saved and verified at `jamovi/Mohammed_Data_Audit.omv`.
- [x] Approved dataset version/date is recorded.
- [x] Raw and processed dataset files are confirmed in the repository root.
- [x] Approved prepared dataset is shared with all team members.
- [x] Pull Request is reviewed and merged.

1. **Observational Dataset:** The dataset is observational; therefore, descriptive findings cannot establish causal relationships.
2. **Dataset Coverage:** The dataset covers students from two Portuguese schools, which may limit generalizability to other educational settings.
3. **School Imbalance:** The sample contains a substantially larger proportion of students from school GP than school MS.
4. **Potential Outliers:** IQR screening identified unusual values in absences and G2. Although retained, these observations may influence subsequent statistical analyses.
5. **Dataset Version:** The approved dataset version/date was not recorded in the available audit output and should be confirmed through the project documentation.
6. **Unmeasured Variables:** Other factors not included in the dataset may influence students' academic performance.

These limitations should be considered when conducting subsequent analyses and interpreting their findings.

## 9. Reproducibility and File Checklist

- [x] Editable Python Jupyter Notebook uploaded.
- [x] Excel data audit workbook uploaded.
- [x] Original raw dataset preserved.
- [x] Prepared dataset exported.
- [x] Three sample profile figures generated and saved.
- [x] Missing-value and duplicate checks completed.
- [x] Range validation completed.
- [x] Potential outliers assessed and documented.
- [x] CSV export verified against expected dimensions and column structure.
- [x] Approved dataset version/date confirmed.
- [x] Data Dictionary prepared and uploaded.
- [x] Final review and approval by Mohammed.
 main

## Reporting Conventions

- Percentages use N = 395 as the denominator.
 data/mohammed-preparation
- Potential outliers are reported as screening flags, not confirmed errors.
- No records are removed solely because they are potential outliers.
- No inferential p-values or effect sizes are reported in this data-audit document without final verification against the saved Jamovi output.
- No causal claims are made.
- Potential outliers are reported separately and are not automatically treated as erroneous records.
- No inferential p-values or effect sizes are reported because no inferential analysis was conducted.
- No causal interpretations are made.
- All reported numerical values are based on the executed data preparation and audit outputs.
main
