* Import the CSV through the SPSS GUI if paths differ.
* File > Import Data > CSV; set delimiter to semicolon.
* Review Variable View and define measurement levels/value labels.
FREQUENCIES VARIABLES=sex school studytime failures schoolsup paid.
DESCRIPTIVES VARIABLES=age absences G1 G2 G3
  /STATISTICS=MEAN STDDEV MIN MAX.
