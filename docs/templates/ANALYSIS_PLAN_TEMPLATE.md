# Analysis Plan — [Member Name]

> Complete this plan before running the final analysis. Replace every `[ENTER]` field. Keep a section marked `Not applicable` only when it genuinely does not apply to your assigned task.

## 1. Assigned task
- Member:
- Assigned folder:
- Analysis title:
- Task status: `Not Started / In Progress / Under Review / Completed`

## 2. Research question and objective
- Research question: `[ENTER THE EXACT QUESTION YOUR ANALYSIS WILL ANSWER]`
- Objective: `[ENTER WHAT YOU WILL MEASURE, DESCRIBE, COMPARE, OR TEST]`
- If inferential testing is planned:
  - Null hypothesis (H0): `[ENTER]`
  - Alternative hypothesis (H1): `[ENTER]`
- For a data-preparation or descriptive-only task, write `Not applicable` for hypotheses and explain why.

## 3. Dataset and sample
- Dataset source: UCI Student Performance.
- File: `student-mat.csv` / approved `student_math_clean.csv`.
- Approved dataset version/date: `[ENTER]`
- Planned sample: `[ENTER THE ELIGIBLE RECORDS]`
- Expected valid N: `[ENTER IF KNOWN; OTHERWISE WRITE "TO BE CONFIRMED"]`
- Missing-data handling: `[STATE HOW MISSING VALUES WILL BE CHECKED AND HANDLED]`
- Exclusion rules, if any: `[ENTER AND JUSTIFY; DO NOT REMOVE RECORDS WITHOUT DOCUMENTATION]`

## 4. Variables

| Role | Variable name | Definition | Data type / measurement level | Coding or units |
|---|---|---|---|---|
| Outcome / target | `[ENTER]` | `[ENTER]` | `[ENTER]` | `[ENTER]` |
| Predictor / grouping variable | `[ENTER]` | `[ENTER]` | `[ENTER]` | `[ENTER]` |
| Additional variable | `[ENTER OR DELETE ROW]` | `[ENTER]` | `[ENTER]` | `[ENTER]` |

Important: treat categorical variables as categorical. Do not assume numeric category codes are equally spaced. For the planned project, `studytime` is an ordinal category, not an exact number of hours.

## 5. Descriptive analysis
State the summaries required before the main analysis:
- Continuous / score variables: `[e.g., N, mean, SD, median, IQR, minimum, maximum]`
- Categorical variables: `[e.g., frequency and percentage]`
- Planned tables and figures: `[ENTER]`

## 6. Planned statistical method

- Primary method / test: `[ENTER THE METHOD YOU PLAN TO USE]`
- Why it answers the research question: `[EXPLAIN]`
- Significance level: `0.05`, unless the course specifies otherwise.
- Software: `Python 3.13 + pandas / NumPy / SciPy / statsmodels / scikit-learn; amCharts 5 for dashboard visualization`

Do not select a test only because it is familiar. Inspect the data and assumptions before confirming the final method.

## 7. Assumptions and diagnostics

| Assumption / diagnostic | How it will be checked | Finding after analysis |
|---|---|---|
| Distribution / outliers | `[ENTER]` | `[COMPLETE AFTER CHECKING]` |
| Independence / study design | `[ENTER]` | `[COMPLETE AFTER CHECKING]` |
| Equal variances, if relevant | `[e.g., Levene's test]` | `[COMPLETE AFTER CHECKING]` |
| Linearity, if relevant | `[e.g., scatterplot / residual plot]` | `[COMPLETE AFTER CHECKING]` |
| Multicollinearity, for regression | `[e.g., VIF]` | `[COMPLETE AFTER CHECKING]` |
| Other method-specific checks | `[ENTER]` | `[COMPLETE AFTER CHECKING]` |

## 8. Alternative method and decision rule
- If the assumptions are not reasonably met, the alternative method will be: `[ENTER]`
- The reason for switching methods will be documented as: `[ENTER]`
- If multiple groups are compared and an overall test is significant, planned post-hoc procedure and multiplicity correction: `[ENTER / NOT APPLICABLE]`

Examples only; choose based on the actual data:
- Standard one-way ANOVA / Welch ANOVA / Kruskal–Wallis.
- Independent-samples t-test / Welch t-test / Mann–Whitney U.
- Pearson correlation / Spearman rank correlation.

## 9. Effect size and uncertainty
- Planned effect size: `[e.g., Cohen's d, eta-squared, epsilon-squared, correlation coefficient, R-squared]`
- Confidence interval to report: `[e.g., 95% CI, if appropriate]`
- Explain how practical importance will be discussed, not only statistical significance: `[ENTER]`

## 10. Regression-specific details (complete only if applicable)
- Dependent variable:
- Predictors:
- Dummy-coded categorical variables:
- Reference category for each categorical variable:
- Model fit measures:
- Diagnostics: residual plots, linearity, homoscedasticity, multicollinearity (VIF), and influential observations.
- Confirm that `G1` and `G2` are excluded from the project's primary explanatory model unless the project scope is explicitly changed and justified.

## 11. Expected deliverables
- [ ] Editable Excel workbook, if used.
- [ ] Python script (`.py`) or notebook (`.ipynb`) and reproducible output files.
- [ ] Python script (`.py`) or notebook (`.ipynb`), if used.
- [ ] Final tables in `results/tables/`.
- [ ] Final figures in `results/figures/`.
- [ ] Completed `report/RESULTS.md`.
- [ ] Completed `report/SLIDE_CONTENT.md`.

## 12. Approval / notes
- Questions or decisions requiring Mohammed's review: `[ENTER]`
- Date plan completed: `[ENTER]`
- Final method confirmed after diagnostics: `[ENTER AFTER REVIEW]`
