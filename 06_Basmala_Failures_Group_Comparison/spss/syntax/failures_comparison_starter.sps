MEANS TABLES=G3 BY failures
  /CELLS=COUNT MEAN STDDEV MEDIAN.
ONEWAY G3 BY failures
  /STATISTICS DESCRIPTIVES HOMOGENEITY
  /PLOT MEANS.
* Select the final test and post-hoc procedure after reviewing assumptions.
