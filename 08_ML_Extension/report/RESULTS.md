# Machine-Learning Extension — Nested-CV Results

## Validation design

The primary evaluation uses **nested cross-validation**: shuffled 5-fold outer validation and 3-fold inner model-family / hyperparameter selection. The inner search minimizes mean absolute error (MAE). Candidate families are Ridge, Random Forest, and Extra Trees. Preprocessing is part of each scikit-learn pipeline and is fitted only on training folds.

## Outer-fold results (mean ± standard deviation)

| Procedure | MAE | RMSE | R² |
|---|---:|---:|---:|
| Nested model-family selection | **3.069 ± 0.204** | **3.977 ± 0.244** | **0.229 ± 0.097** |
| Fixed Random Forest reference | 3.072 ± 0.221 | 3.963 ± 0.254 | 0.234 ± 0.103 |
| Mean-only baseline | 3.434 ± 0.376 | 4.568 ± 0.405 | −0.008 ± 0.010 |

Random Forest was selected in all five outer folds. The final full-data search selected `RandomForestRegressor` with 60 trees, maximum depth 3, minimum leaf size 5, and `max_features=0.8`. The nested procedure lowers MAE by about 10.6% relative to the mean baseline, but differs only marginally from the fixed Random Forest reference. This is improved validation discipline, not a large predictive gain.

Fold standard deviations are not confidence intervals. Five outer folds remain a small validation sample and results are exploratory.

## Error profile from held-out predictions

| Observed G3 band | N | MAE | Mean residual (observed − predicted) |
|---|---:|---:|---:|
| 0 | 38 | 6.55 | −6.55 |
| 1–9 | 92 | 2.97 | −2.70 |
| 10–14 | 192 | 1.72 | +0.73 |
| 15–20 | 73 | 4.94 | +4.94 |

The model shrinks predictions toward the middle: it tends to overpredict very low grades and underpredict high grades. Average MAE therefore hides important performance differences across the grade range.

## Predictive importance

Held-out permutation importance identifies previous failures and absences as the strongest predictive features, followed by school support and age. Studytime contributes little additional predictive value; paid classes have near-zero or slightly negative importance. Importance is not causal evidence.

## Feature and use restrictions

- Inputs: age, absences, studytime, failures, schoolsup, paid.
- Excluded: gender, G1, G2, and row_id.
- The source does not establish that all features are available before G3; this is not a validated early-warning model.
- No independent external school/year or prospective validation set is available.
- Do not use the model for individual student assessment or high-stakes decisions.
- No neural network was added because N=395 does not justify the additional complexity.
