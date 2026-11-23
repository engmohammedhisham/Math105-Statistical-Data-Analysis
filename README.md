# Math 105 — Statistical Data Analysis

**Group 1 | Fall 2026**

A shared workspace for the group's statistical analysis project using **Excel, IBM SPSS Statistics, and Python**.

## Project question

Which selected study-habit and student-background factors are statistically associated with the final mathematics grade (`G3`) in the UCI Student Performance mathematics dataset?

## Dataset

- Official source: https://archive.ics.uci.edu/dataset/320/student+performance
- Use **`student-mat.csv` only**.
- Do not merge it with `student-por.csv`.
- The original CSV uses a semicolon (`;`) delimiter.
- The team leader places the untouched source file in `data/raw/` and the single approved cleaned version in `data/processed/`.
- All members must analyze the same approved cleaned file.

## Repository map

| Folder | Owner | Responsibility |
|---|---|---|
| `data/` | Mohammed | Raw and approved processed dataset |
| `01_Mohammed_Data_Preparation/` | Mohammed | Data audit, cleaning, codebook |
| `02_Saifallah_Descriptive_Statistics/` | Saifallah | Descriptive statistics and G3 distribution |
| `03_Alia_Studytime_Analysis/` | Alia | Study-time categories vs G3 |
| `04_Jana_Correlation_Analysis/` | Jana | Absences vs G3 correlation |
| `05_Mariam_Gender_Group_Comparison/` | Mariam | F vs M group comparison |
| `06_Basmala_Failures_Group_Comparison/` | Basmala | Previous failures vs G3 |
| `07_Bassel_Multiple_Regression/` | Bassel | Multiple regression and diagnostics |
| `presentation/` | Mohammed (coordinated) | Integrated presentation |
| `references/` | All members; Mohammed checks | Sources and software versions |
| `team/` | Mohammed | Roles, tracker, workflow |

Each member should upload work **only to their own folder**, unless the team leader asks otherwise.

## Required files from each member

- Editable Excel workbook (`.xlsx`) when Excel is used.
- SPSS syntax (`.sps`) and final output (`.spv` or exported PDF) when SPSS is used.
- Python script (`.py`) or notebook (`.ipynb`) when Python is used.
- Final tables and figures in the member's `results/` folder.
- A short interpretation in `report/RESULTS.md`.
- A brief note describing the statistical test, why it was selected, assumptions checked, sample size, statistic, p-value, and effect size / confidence interval where applicable.

Do not upload screenshots as the only evidence. Keep the editable source files.

## Collaboration workflow

1. Mohammed creates a **Private** GitHub repository and adds the other six members as collaborators.
2. Each member creates a branch from `main`, for example: `analysis/saifallah-descriptive`.
3. Work only inside your assigned folder.
4. Commit changes regularly with a clear message.
5. Open a Pull Request (PR) to merge your branch into `main`.
6. Mohammed reviews the files and merges the PR after checking completeness.
7. Update `team/TASK_TRACKER.csv` when your task moves to another status.

Suggested statuses: `Not Started`, `In Progress`, `Under Review`, `Completed`.

## Statistical safeguards

- `studytime` is a **category / time band**, not an exact number of hours.
- Treat categorical predictors as categorical; do not assume category codes are equally spaced.
- Choose ANOVA, Welch ANOVA, Kruskal–Wallis, Pearson, Spearman, t-test, or Mann–Whitney based on data checks and assumptions—not by convenience.
- Report effect sizes and confidence intervals where appropriate, not p-values alone.
- Use `p < .001`, not `p = .000`.
- The dataset is observational. Report associations; do not claim causation.
- Exclude `G1` and `G2` from the primary explanatory regression model. They are earlier grades and can dominate the model if the goal is to study background and study-habit factors.

## File naming

Use clear, consistent names:

- `descriptive_g3_summary.xlsx`
- `studytime_anova.sps`
- `absences_spearman.py`
- `gender_group_comparison_results.xlsx`
- `failures_boxplot.png`
- `multiple_regression_diagnostics.ipynb`

Use lowercase, underscores, and meaningful names. Include dates only when versioning is genuinely needed (`2026-12-05`).

## Important

Do not commit passwords, access tokens, private student records, or personal information. Do not overwrite another member's files. For Excel and PowerPoint files, avoid simultaneous editing of the same file; GitHub cannot reliably merge binary Office documents.
