# Basmala — Previous Failures and G3

## Scope
Compare final mathematics grade (`G3`) across the original `failures` categories (0, 1, 2, 3).

## Method
- Primary: Kruskal–Wallis.
- Post-hoc: Dunn pairwise comparisons with Holm adjustment.
- Sensitivity: one-way ANOVA and Welch ANOVA.
- Report effect size and bootstrap confidence interval.
- Keep the original four categories; do not merge 2 and 3 without approval.

## Integrated result
Kruskal–Wallis H(3) = 53.12, p < .001, ε² = .135, stratified-bootstrap 95% CI [.091, .191]. The 0-failure group differs from the 1-, 2-, and 3-failure groups after Dunn–Holm adjustment. The 2- and 3-failure groups are small (n = 17 and 16).

 data/mohammed-preparation
## Reproducibility
Use `python/Basmala_Failures_vs_G3_Analysis.ipynb` or the integrated notebook. Run `py scripts/run_project.py` from the project root. Python replaces SPSS; Jamovi is not used.

- Work on your assigned feature branch.
- Do not commit directly to the shared `main` branch.
- Push changes to your branch and open or update a Pull Request.
- Review the changed files before merging.

## Project scope

This workspace tests whether the final mathematics grade (**G3**, 0–20) differs across the number of previous class failures (**failures**) in the UCI Student Performance **mathematics** dataset (`student-mat.csv` only; do not merge with the Portuguese file).

### Dataset references

The datasets are stored at the repository root, outside this member folder, and are **not** copied here:

- Raw source: `data/raw/student-mat.csv`
- Prepared dataset (approved team version): `data/processed/student_math_clean.csv`

N = 395; no missing values in `failures` or `G3`; no records excluded.

## Assigned work and current status

- [x] Frequency table of `failures` (original UCI coding kept: 0, 1, 2, 3).
- [x] Table of N, Mean, SD, Median, IQR of G3 by `failures`.
- [x] Boxplot of G3 by `failures` with group sizes.
- [x] Check of outliers, homogeneity of variance, and distribution shape.
- [x] Primary test: Kruskal–Wallis; sensitivity: one-way ANOVA and Welch ANOVA.
- [x] Post-hoc: Dunn (Holm / Bonferroni), with Games–Howell and Tukey as parametric checks.
- [x] Effect sizes: ε² and η² (with bootstrap 95% CIs).
- [x] Python re-check of all tables and tests.
- [x] Second-tool check in jamovi 2.7.41 (results agree).
- [x] Excel PivotTable (Count, Average, StdDev of G3) with Box & Whisker chart.
- [x] Interpretation without causal claims.
- [x] Team leader's approval to keep the four original categories as primary (0/1/2/3). A 0/1/2+ sensitivity analysis is included.
- [x] Hand-off to Bassel (failures as a categorical predictor) and to Mohammed (Slide 10).
- [x] Software versions and references recorded in `report/REFERENCES.md` (copy them to the References slide).

Checkboxes reflect the evidence available in this folder. Team-sharing and Pull Request status must be checked in the repository.

## Folder structure

```text
06_Basmala_Failures_vs_G3/
├── excel/
│   ├── Basmala_Failures_vs_G3_Results.xlsx
│   └── Basmala_Pivot.xlsx
├── jamovi/
│   ├── Basmala_Failures_vs_G3.omv
│   └── Basmala_Failures_vs_G3_Output.pdf
├── python/
│   └── failures_vs_G3_analysis.py
├── report/
│   ├── HANDOFF_AND_SPEAKING_NOTES.md
│   ├── REFERENCES.md
│   └── RESULTS.md
└── results/
    ├── figures/
    │   └── boxplot_G3_by_failures.png
    └── tables/
        ├── frequency_failures.csv
        ├── g3_by_failures.csv
        ├── assumption_checks.csv
        ├── overall_tests.csv
        ├── posthoc_dunn.csv
        ├── posthoc_games_howell.csv
        ├── posthoc_tukey.csv
        ├── sensitivity_merged_0_1_2plus.csv
        ├── results_failures.json
        └── python_output.txt
```

## Tools and reproducibility

- **Python:** `python/failures_vs_G3_analysis.py` reads the prepared dataset (default `data/processed/student_math_clean.csv`, or a path given as the first argument) and writes the tables, JSON, and boxplot into `results/`. Requires pandas, numpy, scipy, matplotlib.
- **Excel:** `Basmala_Failures_vs_G3_Results.xlsx` (live formulas for frequency and descriptives; Kruskal–Wallis / Dunn values come from Python, marked in blue) and `Basmala_Pivot.xlsx` (PivotTable and Box & Whisker chart).
- **jamovi 2.7.41:** `jamovi/Basmala_Failures_vs_G3.omv` (descriptives, frequencies, boxplot, one-way ANOVA with Levene / Shapiro–Wilk / Games–Howell, Kruskal–Wallis with Dunn and DSCF, ANOVA with η²) and its exported PDF.

**SPSS note:** As in the rest of the team's workflow, jamovi is used in place of SPSS; there is no SPSS syntax or output in this folder.

**Differences between tools:** jamovi reports Bonferroni-adjusted Dunn p-values (Python also gives Holm). jamovi's Shapiro–Wilk is computed on model residuals; the per-group Shapiro–Wilk values come from Python.

## Results reporting

- `report/RESULTS.md` — full results, interpretation, and limitations.
- `report/REFERENCES.md` — software versions (jamovi, Excel, Python and packages) and references.
- `report/HANDOFF_AND_SPEAKING_NOTES.md` — speaking notes (~2 min, Slide 10), hand-off text for Bassel and Mohammed, and the message to Mohammed about category merging.
- `results/tables/` — editable CSV exports; `results/figures/` — boxplot.

All numbers in these files were computed from the prepared dataset; none were copied from other projects.

## Dataset source

UCI Machine Learning Repository — Student Performance Dataset:
https://archive.ics.uci.edu/dataset/320/student-performance

Cortez, P., & Silva, A. (2008). Using data mining to predict secondary school student performance.
 main
