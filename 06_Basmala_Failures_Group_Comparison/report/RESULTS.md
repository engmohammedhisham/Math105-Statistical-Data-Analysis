# Results — Basmala: Previous Failures vs. Final Mathematics Grade (G3)

## 1. Research Question and Objective

- **Project-level research question:** Which selected study-habit and student-background factors are statistically associated with the final mathematics grade (G3) in the UCI Student Performance mathematics dataset?
- **Question for this deliverable:** Do final mathematics grades (G3) differ across the categories of the number of previous class failures (`failures`)?
- **Member:** Basmala Mahmoud (202511768) — Member 6.
- **Team leader:** Mohammed Hisham Samir Abdel-Aziz (202500703).

## 2. Dataset and Sample

- **Dataset source:** UCI Machine Learning Repository — Student Performance Dataset (mathematics file only).
- **Prepared dataset used:** `data/processed/student_math_clean.csv` (repository root) — the same approved version used by the whole team.
- **Valid N:** 395 (no missing values in `failures` or `G3`; no records excluded).
- **Dependent variable:** `G3`, final mathematics grade (0–20), continuous.
- **Factor:** `failures`, original UCI coding kept (0, 1, 2, 3 = number of past class failures, as in the source file). The variable was set to *Ordinal* in jamovi.

## 3. Frequency Distribution of `failures`

| failures | N | % |
|---:|---:|---:|
| 0 | 312 | 79.0 |
| 1 | 50 | 12.7 |
| 2 | 17 | 4.3 |
| 3 | 16 | 4.1 |

Only the categories 0–3 exist in the data. Categories 2 (n = 17) and 3 (n = 16) are small; they were **not** merged in the primary analysis.

## 4. G3 by `failures` — Descriptive Statistics

| failures | N | Mean | SD | Median | Q1 | Q3 | IQR | Min | Max | G3 = 0 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 312 | 11.25 | 4.17 | 11 | 9.75 | 14.00 | 4.25 | 0 | 20 | 18 |
| 1 | 50 | 8.12 | 4.71 | 9 | 7.00 | 11.75 | 4.75 | 0 | 18 | 10 |
| 2 | 17 | 6.24 | 4.84 | 8 | 0.00 | 9.00 | 9.00 | 0 | 15 | 5 |
| 3 | 16 | 5.69 | 4.19 | 7 | 0.00 | 9.25 | 9.25 | 0 | 10 | 5 |

Mean G3 falls steadily as the number of previous failures rises (11.25 → 8.12 → 6.24 → 5.69). Figure: `results/figures/boxplot_G3_by_failures.png` (group sizes shown under each category); the jamovi boxplot is in `jamovi/Basmala_Failures_vs_G3_Output.pdf`.

## 5. Outliers, Homogeneity of Variance, and Distribution Shape

- **Outliers:** 18 students in group 0 are Tukey outliers (1.5 × IQR); all have G3 = 0. In total 38 students have G3 = 0 (18, 10, 5, 5 in groups 0–3). These are valid recorded values, not data errors, so none were removed.
- **Homogeneity of variance:** Levene (mean-based) F(3, 391) = 1.20, p = .309; Brown–Forsythe (median-based) F(3, 391) = 0.79, p = .502. Variances are not significantly different.
- **Normality (Shapiro–Wilk, within each group, Python):**

| failures | W | p |
|---:|---:|---:|
| 0 | 0.935 | < .001 |
| 1 | 0.875 | < .001 |
| 2 | 0.892 | .049 |
| 3 | 0.795 | .002 |

  Normality is rejected in every group (G3 is left-skewed with a spike at 0), and the groups are small and very unequal (n = 312 / 50 / 17 / 16). jamovi's Shapiro–Wilk on the model residuals agrees (W = 0.952, p < .001).

## 6. Choice of Test

Because normality is violated in every group and groups 2 and 3 are small, the **Kruskal–Wallis test** was chosen as the primary test, with **Dunn's post-hoc test** (multiplicity-adjusted). One-way ANOVA and Welch ANOVA were run as sensitivity checks; Games–Howell and Tukey were run as parametric post-hoc checks. All approaches lead to the same conclusion.

## 7. Overall Test Results

| Test | Statistic | df | p | Effect size |
|---|---:|---|---:|---|
| **Kruskal–Wallis (primary)** | H = 53.12 | 3 | < .001 | ε² = 0.135, 95% bootstrap CI [0.087, 0.199] |
| One-way ANOVA (Fisher) | F = 20.78 | 3, 391 | < .001 | η² = 0.138, 95% bootstrap CI [0.083, 0.214]; ω² = 0.131 |
| Welch ANOVA | F = 18.40 | 3, 36.7 | < .001 | — |
| Spearman ρ (failures vs G3) | ρ = -0.36 | N = 395 | < .001 | moderate negative monotonic association |

**Effect size:** ε² ≈ 0.135 (η² ≈ 0.138) is a medium-to-large effect: about 13–14% of the variation in G3 is associated with the number of previous failures in this sample.

## 8. Post-hoc Comparisons

**Dunn's test (rank-based, tie-corrected), Python.** Holm and Bonferroni adjustments are shown (jamovi reports Bonferroni).

| Pair | z | p (raw) | p (Holm) | p (Bonferroni) |
|---|---:|---:|---:|---:|
| 0 vs 1 | 4.422 | < .001 | < .001 | < .001 |
| 0 vs 2 | 4.266 | < .001 | < .001 | < .001 |
| 0 vs 3 | 4.793 | < .001 | < .001 | < .001 |
| 1 vs 2 | 1.385 | .166 | .332 | .997 |
| 1 vs 3 | 1.932 | .053 | .160 | .320 |
| 2 vs 3 | 0.477 | .633 | .633 | 1.000 |

**Games–Howell (parametric check, unequal variances).**

| Pair | Mean difference | p | 95% CI |
|---|---:|---:|---|
| 0 vs 1 | 3.13 | < .001 | [1.27, 5.00] |
| 0 vs 2 | 5.02 | .003 | [1.62, 8.42] |
| 0 vs 3 | 5.57 | < .001 | [2.50, 8.63] |
| 1 vs 2 | 1.88 | .513 | [-1.81, 5.58] |
| 1 vs 3 | 2.43 | .227 | [-0.96, 5.82] |
| 2 vs 3 | 0.55 | .985 | [-3.72, 4.82] |

Students with **0** previous failures scored significantly higher than students with 1, 2, or 3 failures. Differences among the 1, 2 and 3 failure groups were not significant after adjustment, but n = 17 and n = 16 means low power: a non-significant result is not evidence of no difference.

## 9. Sensitivity Analysis — Merged Categories (0 / 1 / 2+)

Run only as a sensitivity check; the primary analysis keeps the original four categories. Merging requires the team leader's approval.

| Group | N | Mean | SD | Median |
|---|---:|---:|---:|---:|
| 0 | 312 | 11.25 | 4.17 | 11 |
| 1 | 50 | 8.12 | 4.71 | 9 |
| 2+ | 33 | 5.97 | 4.48 | 7 |

Kruskal–Wallis: H(2) = 52.89, p < .001, ε² = 0.134 — same conclusion as with four categories.

## 10. Cross-check Between Tools

Results were computed in Python and re-checked in jamovi 2.7.41 (jamovi replaces SPSS in this team's workflow). The tables, tests and post-hoc comparisons agree.

| Quantity | Python | jamovi |
|---|---|---|
| N per group | 312 / 50 / 17 / 16 | 312 / 50 / 17 / 16 |
| Means | 11.25 / 8.12 / 6.24 / 5.69 | 11.25 / 8.12 / 6.24 / 5.69 |
| SD | 4.17 / 4.71 / 4.84 / 4.19 | 4.17 / 4.71 / 4.84 / 4.19 |
| IQR | 4.25 / 4.75 / 9.00 / 9.25 | 4.25 / 4.75 / 9.00 / 9.25 |
| Levene | F(3, 391) = 1.20, p = .309 | F(3, 391) = 1.20, p = .309 |
| ANOVA (Fisher) | F(3, 391) = 20.78, p < .001 | F(3, 391) = 20.8, p < .001 |
| Welch | F(3, 36.7) = 18.40, p < .001 | F(3, 36.7) = 18.4, p < .001 |
| Kruskal–Wallis | H(3) = 53.12, p < .001 | χ²(3) = 53.1, p < .001 |
| η² / ε² | 0.138 / 0.135 | 0.138 / 0.135 |
| Dunn z (0v1, 0v2, 0v3) | 4.422 / 4.266 / 4.793 | 4.422 / 4.266 / 4.793 |
| Games–Howell p (0v2) | .003 | .003 |

Excel (PivotTable and the results workbook) gave the same counts, means and SDs.

## 11. Interpretation

`failures` is a historical indicator that is strongly associated with final mathematics performance: students with more previous failures tend to have lower G3. The association is clear between "no previous failures" and "any previous failure", while the data cannot separate 1, 2 and 3 failures with confidence because of the small groups. This is an observational association. It does **not** establish that past failures cause lower final grades; unmeasured factors (prior ability, motivation, family and school context) may drive both.

## 12. Limitations

- Observational data from two Portuguese schools (2005–2006); no causal claim is possible.
- Groups 2 and 3 are small (n = 17, 16), so the post-hoc tests among 1/2/3 failures have limited power.
- 38 students have G3 = 0; they were kept as valid recorded values.
