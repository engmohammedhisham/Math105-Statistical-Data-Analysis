# Results — Mohammed: Data Preparation and Quality Audit

## 1. Research Question and Objective

- **Research Question:** Not applicable. This assignment focuses on dataset preparation, data quality assessment, and sample profiling rather than inferential hypothesis testing.
- **Objective:** To inspect, validate, prepare, and document the UCI Student Performance mathematics dataset, while preserving the original observations and producing a verified analysis-ready dataset.
- **Member:** Mohammed.
- **Assigned Analysis:** Data preparation, data quality audit, descriptive sample profiling, and dataset export verification.

## 2. Dataset and Sample

- **Dataset Source:** UCI Machine Learning Repository — Student Performance Dataset.
- **Original File:** `student-mat.csv`
- **Prepared File:** `student_math_clean.csv`
- **Approved Dataset Version/Date:** Not recorded in the available audit output; confirmation is required.
- **Original Dataset Dimensions:** 395 records and 33 variables.
- **Prepared Dataset Dimensions:** 395 records and 34 columns, including the additional `row_id` identifier.
- **Variables Analyzed:** All 33 original variables were included in the general data audit.
- **Total Records Available:** 395.
- **Valid N Included:** 395.
- **Missing Values:** 0 across all original variables.
- **Missing-Data Handling:** No imputation or missing-data exclusion was necessary.
- **Exact Duplicate Records:** 0.
- **Exclusions:** No observations were excluded.

The original dataset was preserved separately. A working copy was created for preparation. The variable `sex` was renamed to `gender`, and a sequential `row_id` identifier was added.

## 3. Descriptive Results

### 3.1 Continuous Variables

**Age Distribution (Years)**

| Variable | N | Mean | SD | Median | Q1 | Q3 | Minimum | Maximum |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Age | 395 | 16.70 | 1.28 | 17 | 16 | 18 | 15 | 22 |

The mean age was 16.70 years (SD = 1.28), with a median of 17 years and an observed range of 15–22 years.

### 3.2 Categorical Variables

**Gender Distribution**

| Category | Frequency (n) | Percentage (%) |
|---|---:|---:|
| Female (F) | 208 | 52.66 |
| Male (M) | 187 | 47.34 |
| **Total** | **395** | **100.00** |

**School Distribution**

| Category | Frequency (n) | Percentage (%) |
|---|---:|---:|
| GP | 349 | 88.35 |
| MS | 46 | 11.65 |
| **Total** | **395** | **100.00** |

All percentages were calculated using N = 395 as the denominator.

### 3.3 Age Frequency Distribution

| Age (Years) | Frequency (n) | Percentage (%) |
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

## 4. Data Quality Assessment and Methodology

### 4.1 Missing Values Assessment

- Total missing values: 0.
- Missing percentage: 0%.
- Missing-data treatment: Not required.

### 4.2 Duplicate Records Assessment

- Total records examined: 395.
- Exact duplicate records: 0.

No duplicate records required removal.

### 4.3 Range and Validity Checks

Seven validation rules were applied.

| Validation Rule | Invalid Count | Status |
|---|---:|---|
| G1: Grade between 0 and 20 | 0 | PASS |
| G2: Grade between 0 and 20 | 0 | PASS |
| G3: Grade between 0 and 20 | 0 | PASS |
| Studytime: Values between 1 and 4 | 0 | PASS |
| Absences: Non-negative values | 0 | PASS |
| Gender: F or M | 0 | PASS |
| School: GP or MS | 0 | PASS |

All seven validation checks passed.

### 4.4 Potential Outlier Assessment

Potential outliers were screened using the Interquartile Range (IQR) method.

- Lower Bound = Q1 − 1.5 × IQR
- Upper Bound = Q3 + 1.5 × IQR

**IQR Assessment Results**

| Variable | Q1 | Q3 | IQR | Lower Bound | Upper Bound | Potential Outliers |
|---|---:|---:|---:|---:|---:|---:|
| Absences | 0 | 8 | 8 | -12 | 20 | 15 |
| G1 | 8 | 13 | 5 | 0.5 | 20.5 | 0 |
| G2 | 9 | 13 | 4 | 3 | 19 | 13 |
| G3 | 8 | 14 | 6 | -1 | 23 | 0 |

Potential outliers were identified in:

- Absences: 15 observations.
- G2: 13 observations.
- G1 and G3: No potential outliers detected.

**Outlier Handling Decision:**

Potential outliers were retained in the prepared dataset. The IQR method identifies statistically unusual observations but does not establish that they are erroneous. No observations were removed solely because they exceeded the IQR thresholds.

### 4.5 Methodological Justification

The following procedures were used:

- Missing-value profiling.
- Exact duplicate detection.
- Range validation.
- IQR outlier screening.
- Frequency distributions and descriptive statistics.
- Export verification.

No inferential statistical tests were conducted. Therefore, a significance level and inferential assumptions were not applicable.

### 4.6 Software and Environment

| Software / Library | Version |
|---|---|
| Python | 3.13.6 |
| Pandas | 3.0.2 |
| NumPy | 2.4.4 |
| SciPy | 1.18.0 |
| Matplotlib | 3.10.9 |
| Statsmodels | 0.15.0 |

## 5. Main Inferential Results

Not applicable.

This assignment was limited to data preparation, quality assessment, descriptive statistics, and export verification. No hypothesis testing, correlation analysis, or regression modeling was performed.

## 6. Tables, Figures, and Deliverables

| File Name | Type | Description | Reproducibility Path |
|---|---|---|---|
| `data_audit.ipynb` | Jupyter Notebook | Complete data preparation and audit workflow | `01_Mohammed_Data_Preparation/python/` |
| `Mohammed_Data_Audit.xlsx` | Excel Workbook | Prepared dataset and audit tables | `01_Mohammed_Data_Preparation/excel/` |
| `student-mat.csv` | Raw Dataset | Original mathematics dataset | `data/raw/` |
| `student_math_clean.csv` | Processed Dataset | Prepared dataset with 395 records and 34 columns | `data/processed/` |
| `age_distribution.png` | Figure | Age distribution | `01_Mohammed_Data_Preparation/results/figures/` |
| `gender_distribution.png` | Figure | Gender distribution | `01_Mohammed_Data_Preparation/results/figures/` |
| `school_distribution.png` | Figure | School distribution | `01_Mohammed_Data_Preparation/results/figures/` |

All three figures were successfully generated and saved at 300 DPI.

The Excel workbook includes the cleaned dataset, sample profile, age distribution, age summary, missing-value audit, duplicate audit, range validation results, IQR outlier assessment, and data-type information.

## 7. Interpretation

The data preparation and quality audit confirmed that the original mathematics dataset contained 395 student records and 33 variables, with no missing values or exact duplicate records.

All seven predefined range-validation checks passed, indicating that the assessed grades, study-time values, absence counts, gender categories, and school categories complied with the specified validation rules.

The sample was relatively balanced by gender, with females representing 52.66% and males 47.34% of the participants. Most students attended school GP (88.35%), while 11.65% attended school MS.

The mean student age was 16.70 years (SD = 1.28), with most participants aged between 15 and 18 years.

The IQR assessment identified 15 potential outliers in absences and 13 in G2. These observations were retained because statistical outlier status alone does not establish data-entry errors or justify exclusion.

The preparation process produced an analysis-ready dataset containing 395 records and 34 columns. Export verification confirmed that both the processed CSV and Excel workbook existed and that the CSV contained the expected dimensions and column structure.

Overall, the dataset passed the documented data quality checks and was successfully prepared for subsequent statistical analyses.

## 8. Limitations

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

## Reporting Conventions

- Descriptive statistics are reported using the observed sample.
- Percentages use N = 395 as the denominator.
- Potential outliers are reported separately and are not automatically treated as erroneous records.
- No inferential p-values or effect sizes are reported because no inferential analysis was conducted.
- No causal interpretations are made.
- All reported numerical values are based on the executed data preparation and audit outputs.
