# Data Dictionary — Student Mathematics Performance Dataset

## 1. Dataset Overview

- **Dataset Name:** Student Performance (Mathematics)
- **Source:** UCI Machine Learning Repository
- **Original File:** `student-mat.csv`
- **Number of Records:** 395
- **Original Variables:** 33
- **Prepared Dataset Columns:** 34
- **Course:** Mathematics
- **Prepared Dataset:** `student_math_clean.csv`

This data dictionary describes the original variables included in the UCI Student Performance Mathematics dataset and the additional identifier introduced during data preparation.

## 2. Variable Definitions

### 2.1 School and Demographic Information

| Variable | Description | Data Type | Coding / Values |
|---|---|---|---|
| school | Student's school | Categorical | GP = Gabriel Pereira; MS = Mousinho da Silveira |
| gender | Recorded sex category (renamed from source field `sex`) | Categorical | F = Female; M = Male |
| age | Student's age in years | Integer | 15–22 |
| address | Type of home address | Categorical | U = Urban; R = Rural |
| famsize | Family size | Categorical | LE3 = 3 or fewer; GT3 = More than 3 |
| Pstatus | Parents' cohabitation status | Categorical | T = Living together; A = Apart |

### 2.2 Parents' Education and Occupation

| Variable | Description | Data Type | Coding / Values |
|---|---|---|---|
| Medu | Mother's education level | Ordinal | 0 = None; 1 = Primary; 2 = 5th–9th grade; 3 = Secondary; 4 = Higher education |
| Fedu | Father's education level | Ordinal | 0 = None; 1 = Primary; 2 = 5th–9th grade; 3 = Secondary; 4 = Higher education |
| Mjob | Mother's occupation | Categorical | teacher, health, services, at_home, other |
| Fjob | Father's occupation | Categorical | teacher, health, services, at_home, other |

### 2.3 Family and School-Related Information

| Variable | Description | Data Type | Coding / Values |
|---|---|---|---|
| reason | Reason for choosing the school | Categorical | home, reputation, course, other |
| guardian | Student's guardian | Categorical | mother, father, other |
| traveltime | Home-to-school travel time | Ordinal | 1 = Less than 15 min; 2 = 15–30 min; 3 = 30–60 min; 4 = More than 60 min |
| studytime | Weekly study time | Ordinal | 1 = Less than 2 hours; 2 = 2–5 hours; 3 = 5–10 hours; 4 = More than 10 hours |
| failures | Number of previous class failures | Categorical (source-coded count) | Observed categories: 0, 1, 2, 3; treated as categorical in the inferential analyses |
| schoolsup | Extra educational support | Binary | yes, no |
| famsup | Family educational support | Binary | yes, no |
| paid | Extra paid classes in the subject | Binary | yes, no |
| activities | Participation in extracurricular activities | Binary | yes, no |
| nursery | Attended nursery school | Binary | yes, no |
| higher | Desire to pursue higher education | Binary | yes, no |
| internet | Internet access at home | Binary | yes, no |
| romantic | In a romantic relationship | Binary | yes, no |

### 2.4 Social, Lifestyle, and Health Information

| Variable | Description | Data Type | Coding / Values |
|---|---|---|---|
| famrel | Quality of family relationships | Ordinal | 1 = Very bad; 2–4 = Intermediate levels; 5 = Excellent |
| freetime | Free time after school | Ordinal | 1 = Very low; 2–4 = Intermediate levels; 5 = Very high |
| goout | Frequency of going out with friends | Ordinal | 1 = Very low; 2–4 = Intermediate levels; 5 = Very high |
| Dalc | Workday alcohol consumption | Ordinal | 1 = Very low; 2–4 = Intermediate levels; 5 = Very high |
| Walc | Weekend alcohol consumption | Ordinal | 1 = Very low; 2–4 = Intermediate levels; 5 = Very high |
| health | Current health status | Ordinal | 1 = Very bad; 2–4 = Intermediate levels; 5 = Very good |
| absences | Number of school absences | Integer | Non-negative; observed range in this supplied mathematics sample: 0–75 |

### 2.5 Academic Performance

| Variable | Description | Data Type | Coding / Values |
|---|---|---|---|
| G1 | First-period mathematics grade | Numeric | 0–20 |
| G2 | Second-period mathematics grade | Numeric | 0–20 |
| G3 | Final mathematics grade | Numeric | 0–20 |

## 3. Additional Prepared Variable

| Variable | Description | Data Type | Coding / Values |
|---|---|---|---|
| row_id | Sequential identifier assigned to each student record during data preparation | Integer | 1–395 |

## 4. Data Preparation Transformations

The following transformations were applied to the original dataset:

1. The original dataset was preserved without modifying its source file.
2. A separate working copy was created for data preparation.
3. The variable `sex` was renamed to `gender` in the prepared dataset.
4. A sequential identifier named `row_id` was added.
5. No observations were removed during preparation.
6. No missing-value imputation was required.
7. Potential outliers were identified and retained for subsequent analysis.

## 5. Dataset Structure

| Dataset | Records | Columns | Description |
|---|---:|---:|---|
| Original Dataset | 395 | 33 | Original UCI mathematics dataset |
| Prepared Dataset | 395 | 34 | Original variables with `sex` renamed to `gender` and `row_id` added |

## 6. Variable Classification Summary

| Variable Group | Number of Variables |
|---|---:|
| School and Demographic Information | 6 |
| Parents' Education and Occupation | 4 |
| Family and School-Related Information | 13 |
| Social, Lifestyle, and Health Information | 7 |
| Academic Performance | 3 |
| **Total Original Variables** | **33** |
| Additional Prepared Identifier | 1 |
| **Total Prepared Columns** | **34** |

## 7. Important Notes

- Categorical variables should be interpreted according to their documented coding.
- Ordinal variables represent ordered categories and should not automatically be treated as continuous measurements.
- Binary variables use yes/no or two-category coding.
- Academic grades range from 0 to 20.
- `G3` represents the final mathematics grade.
- `row_id` is an administrative identifier and should not be interpreted as a student characteristic.
- `gender` is the prepared variable name corresponding to the original `sex` field.
- The original dataset coding is preserved unless explicitly documented otherwise.

## 8. Data Source and Reference

**UCI Machine Learning Repository**

Student Performance Dataset.

https://archive.ics.uci.edu/dataset/320/student+performance

Reference:

Cortez, P., & Silva, A. (2008). Using data mining to predict secondary school student performance.

## Observed Sample Range Note
The supplied `student-mat.csv` file has observed `absences` values from 0 to 75. This is the observed range in this file; do not replace it with a broader source-documented range when describing this sample.
