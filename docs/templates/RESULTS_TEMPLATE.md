# Results — [Member Name / Analysis Title]

> Complete this report only after running the analysis on the approved dataset. Replace every placeholder with a verified value. Delete sections that are genuinely not applicable. Never invent results.

## 1. Research question and objective
- Research question:
- Objective:
- Member:
- Assigned analysis:

## 2. Dataset and sample
- Dataset source: UCI Student Performance.
- File used: `student_math_clean.csv`
- Approved dataset version/date:
- Variables analyzed:
- Total records available:
- Valid N included in this analysis:
- Missing values:
- Missing-data handling:
- Any exclusions and reasons:

## 3. Descriptive results

### 3.1 Continuous / score variables
| Variable | N | Mean | SD | Median | Q1 | Q3 | Minimum | Maximum |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `[VARIABLE]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` |

### 3.2 Categorical variables / groups
| Variable / category | Frequency (n) | Percentage (%) |
|---|---:|---:|
| `[CATEGORY]` | `[ ]` | `[ ]` |

Add or remove rows as needed. State the denominator used for percentages.

## 4. Method and justification
- Primary statistical method / test:
- Why this method was selected:
- Software and exact version:
- Significance level:
- Assumptions / diagnostics checked:
- Were assumptions reasonably supported? Explain:
- Alternative method considered or used, if applicable:

## 5. Main inferential results

Complete only the fields relevant to your method.

### Group comparison / hypothesis testing
- Test name:
- Test statistic:
- Degrees of freedom, if applicable:
- p-value:
- Group difference / estimate:
- 95% confidence interval, if applicable:
- Effect size:
- Post-hoc method and multiplicity correction, if applicable:

### Correlation
- Correlation method: `Pearson / Spearman`
- Coefficient (`r` or `rho`):
- p-value:
- Valid paired N:
- Direction and strength:
- Confidence interval, if available:

### Multiple linear regression
- Dependent variable:
- Predictors and reference categories:
- Analysis N:
- R-squared:
- Adjusted R-squared:
- Overall F-statistic, degrees of freedom, and p-value:
- Coefficients table:

| Predictor / category | B | Standard Error | Standardized Beta, if available | 95% CI | p-value |
|---|---:|---:|---:|---|---:|
| `[MODEL TERM]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` |

- Diagnostics: residual pattern, Q-Q plot, homoscedasticity, VIF, and influential cases.

## 6. Tables and figures
| File name | Type | What it shows | Source file / reproducibility path |
|---|---|---|---|
| `[FILE NAME]` | `[TABLE / FIGURE]` | `[DESCRIPTION]` | `[PATH]` |

All figures must have readable titles, axis labels, units, and group labels. The final values must match the analysis output.

## 7. Interpretation
Write a concise academic interpretation that:
1. Answers the research question directly.
2. Reports the key statistic(s), p-value, and effect size / confidence interval where appropriate.
3. Explains the direction and practical meaning of the result.
4. Distinguishes statistical significance from practical importance.
5. Avoids causal claims because this is an observational dataset.

`[WRITE THE FINAL RESULTS PARAGRAPH HERE]`

## 8. Limitations
Discuss relevant limitations, such as:
- Observational data and inability to establish causation.
- Dataset coverage of two Portuguese schools.
- Small or imbalanced groups, if present.
- Assumption violations or influential observations.
- Unmeasured variables and model limitations.

`[WRITE THE LIMITATIONS RELEVANT TO YOUR ANALYSIS]`

## 9. Reproducibility and file checklist
- [ ] Editable source file is uploaded.
- [ ] Python code/notebook and reproducible output files are uploaded.
- [ ] Tables and figures are saved in the correct folders.
- [ ] Reported values match the saved output.
- [ ] Dataset version is identified.
- [ ] No unverified or invented values remain.
- [ ] Results are ready for Mohammed's review.

## Reporting conventions
- Report an exact p-value to three decimal places when practical.
- If the value is smaller than .001, report `p < .001`; never report `p = .000`.
- Do not write “accept H0” solely because a result is not statistically significant. Use “fail to reject H0” where hypothesis-test language is required.
- Report effect sizes and confidence intervals where appropriate, not p-values alone.
