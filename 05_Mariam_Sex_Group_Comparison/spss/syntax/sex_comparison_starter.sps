EXAMINE VARIABLES=G3 BY sex
  /PLOT BOXPLOT
  /STATISTICS DESCRIPTIVES.
T-TEST GROUPS=sex('F' 'M')
  /VARIABLES=G3
  /CRITERIA=CI(.95).
* Review Levene's test; use the appropriate row or a nonparametric alternative.
