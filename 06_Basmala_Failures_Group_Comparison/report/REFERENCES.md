# References and Software Versions — Basmala (Member 6)

## Software used

| Tool | Version | Used for |
|---|---|---|
| jamovi | 2.7.41 | Descriptives, frequencies, boxplot, one-way ANOVA (Levene, Shapiro–Wilk, Games–Howell), Kruskal–Wallis with Dunn and DSCF, ANOVA with η² |
| Microsoft Excel for Microsoft 365 | Version 2611 (Build 20625.20206 Click-to-Run), Current Channel | PivotTable (Count, Average, StdDev of G3), Box & Whisker chart, results workbook |
| Python | 3.13.18 | Re-computation of tables and tests (`python/failures_vs_G3_analysis.py`) |
| pandas | 3.0.5 | Data handling |
| NumPy | 2.5.3 | Numerical computation |
| SciPy | 1.18.1 | Statistical tests (Kruskal–Wallis, ANOVA, Levene, Shapiro–Wilk, Spearman, Tukey HSD) |
| Matplotlib | 3.11.2 | Boxplot figure |

The Python versions above are those of the environment that generated the files in `results/`.

## Data source

Cortez, P., & Silva, A. (2008). Using data mining to predict secondary school student performance. In A. Brito & J. Teixeira (Eds.), *Proceedings of 5th FUture BUsiness TEChnology Conference (FUBUTEC 2008)* (pp. 5–12). EUROSIS.

UCI Machine Learning Repository — Student Performance Dataset. https://archive.ics.uci.edu/dataset/320/student-performance

## Software references

The jamovi project (2025). *jamovi* (Version 2.7) [Computer software]. https://www.jamovi.org

R Core Team (2025). *R: A language and environment for statistical computing* (Version 4.5) [Computer software]. https://cran.r-project.org (used internally by jamovi).

Fox, J., & Weisberg, S. (2024). *car: Companion to Applied Regression* [R package]. https://cran.r-project.org/package=car (Levene's test in jamovi).

Microsoft Corporation. *Microsoft Excel for Microsoft 365* (Version 2611, Build 20625.20206) [Computer software].

Python Software Foundation. *Python* (Version 3.13) [Computer software]. https://www.python.org

Virtanen, P., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods, 17*, 261–272.

McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61.

Harris, C. R., et al. (2020). Array programming with NumPy. *Nature, 585*, 357–362.

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95.
