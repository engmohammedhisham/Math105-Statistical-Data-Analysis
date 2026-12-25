# Model Card — Nested-CV Selected G3 Prediction Model

## Intended use
Academic demonstration only. This model estimates final mathematics grade (G3) from a limited set of background and study-related fields. It is not validated for real student assessment, placement, intervention, early-warning or other high-stakes decisions.

## Target and inputs
- Target: `G3`, final mathematics grade (0–20).
- Inputs: `age, absences, studytime, failures, schoolsup, paid`.
- `G1`, `G2`, `gender`, and `row_id` are excluded from the primary model.
- The source does not provide enough temporal detail to prove that every input would be available before the final grade; this is retrospective exploratory prediction, not a validated early-warning system.

## Model selection
A compact search compared Ridge, Random Forest, and Extra Trees. The inner 3-fold CV selected model family and hyperparameters by MAE. Random Forest was selected in 5 of 5 outer folds. The final fitted model selected on all records is `RandomForestRegressor`.

Best full-data search parameters:

```json
{
  "model": "RandomForestRegressor",
  "model__max_depth": 3,
  "model__max_features": 0.8,
  "model__min_samples_leaf": 5,
  "model__n_estimators": 60
}
```

## Validation design
- Outer validation: shuffled 5-fold KFold, seed 42.
- Inner selection: shuffled 3-fold KFold, fold-specific seeds.
- Primary metric: MAE; RMSE and R² are secondary.
- The outer test folds evaluate the complete inner model-selection procedure.
- Fold standard deviations describe variation across the five outer folds; they are not confidence intervals.

| Procedure | MAE | RMSE | R² |
|---|---:|---:|---:|
| Nested model-family selection (primary) | 3.069 ± 0.204 | 3.977 ± 0.244 | 0.229 ± 0.097 |
| Fixed Random Forest reference | 3.072 ± 0.221 | 3.963 ± 0.254 | 0.234 ± 0.103 |
| Mean baseline | 3.434 ± 0.376 | 4.568 ± 0.405 | -0.008 ± 0.010 |

MAE improvement over mean baseline: 10.6% on the nested outer folds. This is a modest exploratory improvement, not proof of operational usefulness.

## Model stability
Selected estimator by outer fold: RandomForestRegressor, RandomForestRegressor, RandomForestRegressor, RandomForestRegressor, RandomForestRegressor. Tree-depth choices from the selected outer-fold estimators: 5, 3, 5, 3, 5. With five outer folds, selection frequency is a rough stability diagnostic, not a population probability.

## Limitations
- Only 395 records from two Portuguese secondary schools in 2005–2006.
- No independent school, year, or prospective validation set is available.
- Outer-fold standard deviations are not confidence intervals.
- Prediction errors remain several grade points.
- Some input variables may be measured during the same period as the outcome; temporal availability is not established.
- Permutation importance is predictive, not causal.
- Do not use predictions to make decisions about individual students.
