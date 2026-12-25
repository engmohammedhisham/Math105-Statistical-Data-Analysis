# Machine-Learning Extension

The ML extension is implemented in `src/advanced_ml.py` and integrated into `scripts/run_project.py`. It compares Ridge, Random Forest, and Extra Trees using nested cross-validation (5 outer folds, 3 inner folds). MAE is the model-selection metric. Preprocessing remains inside each pipeline to avoid leakage.

Run from the project root:

```powershell
py scripts/run_project.py
```

Review `results/tables/ml_nested_cv_*.csv`, `results/figures/ml_*.png`, `models/MODEL_CARD.md`, and the in-dashboard ML validation section.

Current nested outer-fold results: MAE 3.069 ± 0.204, RMSE 3.977 ± 0.244, R² 0.229 ± 0.097; mean-only baseline MAE 3.434 ± 0.376. Random Forest was selected in all five outer folds.

The model is exploratory only, has no external validation, and is not suitable for individual student decisions.
