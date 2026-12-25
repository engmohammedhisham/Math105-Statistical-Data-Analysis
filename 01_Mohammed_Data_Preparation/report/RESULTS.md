# Data Preparation and Quality Audit — Results

## Dataset
The supplied mathematics file contains 395 records and 33 original variables. The prepared file contains 395 records and 34 columns after adding a sequential `row_id` and renaming `sex` to `gender`.

## Quality checks
- Missing values: 0 in the raw file and 0 in the prepared file.
- Exact duplicate rows: 0.
- Raw-to-prepared transformation: exact match after the documented rename and generated row number.
- `G3` values are within 0–20.
- `studytime` uses only 1–4.
- `gender` uses only F and M.
- `absences` is non-negative.
- All documented checks pass.

## Potential outliers
The 1.5 × IQR rule flags 15 observations for absences and 13 for G2. These are screening flags, not confirmed data errors. All observations were retained. The observed absences range in this supplied mathematics sample is 0–75.

## Sample profile
- Age: mean 16.70 years (SD 1.28), median 17, range 15–22.
- F: 208 (52.66%); M: 187 (47.34%).
- School GP: 349 (88.35%); MS: 46 (11.65%).

## Reproducibility
The integrated pipeline is `src/analysis_pipeline.py`; run `py scripts/run_project.py` from the project root. Detailed machine-readable results are in `results/tables/` and figures in `results/figures/`.
