# References and Software Versions

Use APA 7 style unless the course instructor specifies another format. Include only sources that were actually used in the project or in interpreting the results.

## 1. Dataset source

Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T

Dataset page: https://archive.ics.uci.edu/dataset/320/student+performance

The project uses the mathematics file `student-mat.csv` only. The UCI repository provides separate mathematics and Portuguese-language files; do not describe the analysis as using both unless the project scope is formally changed.

## 2. Original dataset paper

Cortez, P., & Silva, A. M. G. (2008). Using data mining to predict secondary school student performance. *Proceedings of the 5th Annual Future Business Technology Conference*.

Use this reference when discussing the original dataset study or its data-mining context. Do not add page numbers unless verified from the paper copy used.

## 3. Statistical-method references

The following are suitable methodological references. Retain only the items that correspond to methods actually used in the final analysis.

- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.  
  Use for effect-size concepts and interpretation.

- Field, A. (2018). *Discovering statistics using IBM SPSS Statistics* (5th ed.). SAGE.  
  Use as a general reference for descriptive statistics, t-tests, ANOVA, correlation, and regression.

- Kruskal, W. H., & Wallis, W. A. (1952). Use of ranks in one-criterion variance analysis. *Journal of the American Statistical Association, 47*(260), 583–621. https://doi.org/10.1080/01621459.1952.10483441  
  Use if the Kruskal–Wallis test is reported.

- Spearman, C. (1904). The proof and measurement of association between two things. *The American Journal of Psychology, 15*(1), 72–101. https://doi.org/10.2307/1412159  
  Use if Spearman's rank correlation is reported.

- Student. (1908). The probable error of a mean. *Biometrika, 6*(1), 1–25. https://doi.org/10.2307/2331554  
  Use if an independent-samples t-test is reported and the original test reference is required.

- Welch, B. L. (1951). On the comparison of several mean values: An alternative approach. *Biometrika, 38*(3–4), 330–336. https://doi.org/10.1093/biomet/38.3-4.330  
  Use if Welch's ANOVA or Welch's unequal-variance approach is reported.

## 4. Software and package versions

Complete this table using the versions actually installed and used by the team. Do not guess or copy a version from another computer.

| Software / package | Version actually used | Where to verify |
|---|---|---|
| Microsoft Excel | `[ENTER VERSION / BUILD]` | Excel > File > Account > About Excel |
| IBM SPSS Statistics | `[ENTER VERSION]` | Help > About |
| Python | `[ENTER VERSION]` | Run `python --version` |
| pandas | `[ENTER VERSION]` | Run `python -c "import pandas; print(pandas.__version__)"` |
| NumPy | `[ENTER VERSION]` | Run `python -c "import numpy; print(numpy.__version__)"` |
| SciPy | `[ENTER VERSION]` | Run `python -c "import scipy; print(scipy.__version__)"` |
| statsmodels | `[ENTER VERSION]` | Run `python -c "import statsmodels; print(statsmodels.__version__)"` |
| Matplotlib | `[ENTER VERSION]` | Run `python -c "import matplotlib; print(matplotlib.__version__)"` |

## 5. Dataset license and attribution

The UCI dataset page identifies the dataset license as Creative Commons Attribution 4.0 International (CC BY 4.0). Preserve the dataset attribution when redistributing or adapting the data. Check the official dataset page for the license terms.

## 6. Citation rules for the report

- Cite the UCI dataset wherever the data source is introduced.
- Cite the original paper when discussing the dataset's original study.
- Cite methodological sources that support methods actually used.
- Cite external sources for claims that are not results from the team's own analysis.
- Do not cite software versions that were not used.
- Keep the reference list consistent with in-text citations.
