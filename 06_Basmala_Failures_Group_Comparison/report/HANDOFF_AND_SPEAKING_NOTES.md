# Member 6 – Previous Failures vs. Final Math Grade (G3)

## A. Speaking notes (~2:00, Slide 10)
1. **Question (RQ5):** Does the final math grade (G3) differ across the number of previous class failures?
2. **Data:** N = 395. failures takes values 0, 1, 2, 3 with n = 312, 50, 17, 16 (79.0%, 12.7%, 4.3%, 4.1%). Original UCI coding kept.
3. **Descriptives:** Mean G3 falls as failures rise: 11.25 → 8.12 → 6.24 → 5.69 (medians 11, 9, 8, 7).
4. **Why Kruskal–Wallis:** Variances were similar (Levene p = .309), but G3 is non-normal in every group (Shapiro–Wilk, left-skewed with 38 students at G3 = 0) and groups 2 and 3 are small. ANOVA and Welch were run as sensitivity checks and gave the same conclusion.
5. **Result:** Kruskal–Wallis H(3) = 53.12, p < .001, ε² = 0.135, 95% CI [0.087, 0.199] – a medium-to-large effect. Spearman ρ = −0.36, p < .001.
6. **Post-hoc (Dunn, Holm):** 0 failures differ from 1, 2 and 3 failures (all p < .001). Differences among 1, 2, 3 were not significant after adjustment, but n = 17 and 16 means low power.
7. **Caution:** failures is a historical indicator associated with performance; it does not establish the cause of the final grade (observational data, two schools, 2005–2006).

### Likely Q&A
- *Why not ANOVA?* Non-normal in all groups + small unequal groups; ANOVA/Welch agree anyway.
- *Why keep the G3 = 0 students?* They are valid recorded values, not errors; documented, not removed.
- *Why not merge groups 2 and 3?* Only after agreement with the team leader; a 0/1/2+ sensitivity analysis gave the same result (H = 52.89, ε² = 0.134).

## B. Hand-off to Mohammed (Slide 10 content)
- Table: failures | N | Mean | SD | Median | IQR (Table 2 in `excel/Basmala_Failures_vs_G3_Results.xlsx`; CSV: `results/tables/g3_by_failures.csv`)
- Figure: `results/figures/boxplot_G3_by_failures.png`
- One-line result: "G3 differs across failures categories, H(3) = 53.12, p < .001, ε² = 0.135; students with no previous failures scored significantly higher than all other groups."

## C. Hand-off to Bassel
- failures distribution: 0 = 312, 1 = 50, 2 = 17, 3 = 16.
- Suggested coding as categorical predictor: reference category = 0 failures.
- Note: groups 2 and 3 are small; he should check this when interpreting coefficients.

## D. Message to Mohammed about merging (copy/paste)
"Hi Mohammed, in the primary failures analysis I kept the original four categories (0, 1, 2, 3; n = 312, 50, 17, 16) and did not merge. As a sensitivity check I also ran 0 / 1 / 2+ (n = 312, 50, 33); the conclusion is the same. Do you approve keeping the four-category version as primary?"

## E. Python vs jamovi cross-check (jamovi 2.7.41 replaces SPSS)

| Quantity | Python | jamovi | Match |
|---|---|---|---|
| Frequencies (0/1/2/3) | 312 / 50 / 17 / 16 | 312 / 50 / 17 / 16 | Yes |
| Group means | 11.25 / 8.12 / 6.24 / 5.69 | 11.25 / 8.12 / 6.24 / 5.69 | Yes |
| Group SD | 4.17 / 4.71 / 4.84 / 4.19 | 4.17 / 4.71 / 4.84 / 4.19 | Yes |
| Group medians | 11 / 9 / 8 / 7 | 11 / 9 / 8 / 7 | Yes |
| IQR | 4.25 / 4.75 / 9.00 / 9.25 | 4.25 / 4.75 / 9.00 / 9.25 | Yes |
| Levene (mean-based) | F(3,391) = 1.20, p = .309 | F(3,391) = 1.20, p = .309 | Yes |
| ANOVA (Fisher) | F(3,391) = 20.78, p < .001 | F(3,391) = 20.8, p < .001 | Yes |
| Welch | F(3, 36.7) = 18.40, p < .001 | F(3, 36.7) = 18.4, p < .001 | Yes |
| Kruskal-Wallis | H(3) = 53.12, p < .001 | chi2(3) = 53.1, p < .001 | Yes |
| eta2 / epsilon2 | 0.138 / 0.135 | 0.138 / 0.135 | Yes |
| Dunn z (0v1, 0v2, 0v3) | 4.422 / 4.266 / 4.793 | 4.422 / 4.266 / 4.793 | Yes |
| Dunn 1 vs 3, Bonferroni p | .320 | .320 | Yes |
| Games-Howell 0 vs 2 | 5.02, p = .003 | 5.02, p = .003 | Yes |

Notes:
- jamovi reports Bonferroni-adjusted Dunn p-values (Python also gives Holm).
- jamovi's Shapiro-Wilk is on the model residuals (W = 0.952, p < .001); per-group Shapiro-Wilk comes from Python.
- jamovi project: `jamovi/Basmala_Failures_vs_G3.omv`; exported output: `jamovi/Basmala_Failures_vs_G3_Output.pdf`.

## F. TODO before delivery
- [ ] Send the message in section D to Mohammed and record his answer on the four-category primary analysis.
- [ ] Hand off section C to Bassel and section B to Mohammed.
- [x] Versions and references are in `REFERENCES.md`; copy them to the References slide.
