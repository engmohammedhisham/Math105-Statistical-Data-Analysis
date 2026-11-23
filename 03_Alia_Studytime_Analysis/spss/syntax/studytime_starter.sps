MEANS TABLES=G3 BY studytime
  /CELLS=COUNT MEAN STDDEV MEDIAN.
ONEWAY G3 BY studytime
  /STATISTICS DESCRIPTIVES HOMOGENEITY
  /PLOT MEANS.
* Select the final test and post-hoc procedure after reviewing assumptions.
