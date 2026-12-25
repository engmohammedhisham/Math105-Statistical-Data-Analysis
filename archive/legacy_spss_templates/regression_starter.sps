* Prepare dummy variables for categorical predictors before running this model.
* Do not include G1 or G2 in the primary explanatory model.
REGRESSION
  /DEPENDENT G3
  /METHOD=ENTER absences age
  /STATISTICS COEFF OUTS R ANOVA COLLIN CI(95)
  /PLOT SCATTER(*ZPRED,*ZRESID) NPPLOT
  /RESIDUALS DURBIN.
* Add documented dummy-coded categorical predictors before final analysis.
