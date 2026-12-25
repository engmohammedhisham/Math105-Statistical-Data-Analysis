# Multiple Linear Regression — Results

An OLS model predicted final mathematics grade (G3) from age, absences, studytime, failures, gender, schoolsup, and paid (N = 395). `G1` and `G2` were excluded to avoid prior-grade leakage. The model had R² = .188 and adjusted R² = .165; the HC3-robust overall test was F(11, 383) = 7.11, p < .001. Heteroskedasticity was detected by Breusch–Pagan (p = .0025), so HC3 robust standard errors and 95% confidence intervals are reported. Maximum VIF was 1.61.

After Holm correction across the 11 non-intercept coefficient tests, the three previous-failures contrasts and the conditional gender coefficient remain significant:
- One previous failure vs zero: −2.89 G3 points (HC3 95% CI [−4.36, −1.42]), adjusted p = .001.
- Two previous failures vs zero: −4.80 ([−7.29, −2.32]), adjusted p = .002.
- Three previous failures vs zero: −4.81 ([−7.21, −2.41]), adjusted p = .001.
- M vs F, conditional on the other predictors: +1.35 ([0.44, 2.25]), adjusted p = .030.

Some terms have raw p-values below .05 but do not remain significant after this correction: studytime category 3 vs 1 (raw p = .024, adjusted p = .166), age (raw p = .039, adjusted p = .235), and schoolsup (raw p = .042, adjusted p = .235). Absences (raw p = .054) and paid (raw p = .422) are not significant.

The adjusted gender coefficient tests a different question from the unadjusted F/M group comparison. The latter has Holm-adjusted p = .119 across the four primary bivariate hypotheses. These are not contradictory results: one is a conditional regression coefficient and the other is an unadjusted group comparison.

The negative coefficient for `schoolsup` should not be interpreted as evidence that support lowers grades; students receiving extra support may differ systematically because support is targeted. All results are adjusted associations, not causal effects.
