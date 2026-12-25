"""Nested cross-validation model selection for the Math 105 student-performance project.

The outer folds estimate the generalization of the model-selection procedure.
The inner folds choose estimator family and hyperparameters using MAE.
No target-derived prior grades (G1/G2) or row identifiers are used as inputs.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import ExtraTreesRegressor, RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GridSearchCV, KFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEED = 42
FEATURES = ["age", "absences", "studytime", "failures", "schoolsup", "paid"]
NUMERIC = ["age", "absences"]
CATEGORICAL = ["studytime", "failures", "schoolsup", "paid"]


def _json_safe(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): _json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(v) for v in value]
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating,)):
        return None if not np.isfinite(value) else float(value)
    if isinstance(value, (np.bool_,)):
        return bool(value)
    if isinstance(value, float) and not np.isfinite(value):
        return None
    return value


def _clean_params(params: dict) -> dict:
    cleaned = {}
    for key, value in params.items():
        if key == "model":
            cleaned[key] = type(value).__name__
        elif isinstance(value, (np.integer,)):
            cleaned[key] = int(value)
        elif isinstance(value, (np.floating,)):
            cleaned[key] = float(value)
        else:
            cleaned[key] = value
    return cleaned


def _pipeline() -> Pipeline:
    preprocessor = ColumnTransformer(
        transformers=[
            ("numeric", StandardScaler(), NUMERIC),
            ("categorical", OneHotEncoder(handle_unknown="ignore", sparse_output=False), CATEGORICAL),
        ],
        remainder="drop",
        sparse_threshold=0,
    )
    return Pipeline([("preprocess", preprocessor), ("model", Ridge())])


def _parameter_grid() -> list[dict]:
    # Small, pre-declared search space: avoid an excessive search on N=395.
    return [
        {"model": [Ridge()], "model__alpha": [1.0, 10.0]},
        {
            "model": [RandomForestRegressor(random_state=SEED, n_jobs=1)],
            "model__n_estimators": [60],
            "model__max_depth": [3, 5],
            "model__min_samples_leaf": [5],
            "model__max_features": [0.8],
        },
        {
            "model": [ExtraTreesRegressor(random_state=SEED, n_jobs=1)],
            "model__n_estimators": [60],
            "model__max_depth": [3, 5],
            "model__min_samples_leaf": [5],
            "model__max_features": [0.8],
        },
    ]


def _score(y_true: np.ndarray, pred: np.ndarray) -> dict:
    return {
        "MAE": float(mean_absolute_error(y_true, pred)),
        "RMSE": float(mean_squared_error(y_true, pred) ** 0.5),
        "R2": float(r2_score(y_true, pred)),
    }


def _make_ml_figures(root: Path, summary: pd.DataFrame, importance: pd.DataFrame, error_profile: pd.DataFrame) -> None:
    figure_dir = root / "results" / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(9, 4.8))
    order = summary.sort_values("MAE_mean", ascending=True)
    colors = ["#8fc6c5" if name == "Nested model-family selection" else "#d6b978" if name == "Mean baseline" else "#8ca2bd" for name in order["model"]]
    bars = ax.barh(order["model"], order["MAE_mean"], xerr=order["MAE_sd"], color=colors, edgecolor="#24384b", capsize=4)
    ax.set_xlabel("Mean absolute error (G3 grade points)")
    ax.set_title("Nested cross-validation: model comparison")
    ax.grid(axis="x", alpha=.22)
    ax.set_axisbelow(True)
    ax.invert_yaxis()
    for bar, value in zip(bars, order["MAE_mean"]):
        ax.text(value + .025, bar.get_y() + bar.get_height()/2, f"{value:.2f}", va="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(figure_dir / "ml_model_comparison.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 4.8))
    imp = importance.sort_values("mean_permutation_importance", ascending=True)
    ax.barh(imp["feature"], imp["mean_permutation_importance"], xerr=imp["sd_across_outer_folds"], color="#8fc6c5", edgecolor="#24384b", capsize=4)
    ax.axvline(0, color="#d6b978", linewidth=1)
    ax.set_xlabel("Increase in held-out MAE when feature is shuffled")
    ax.set_title("Nested outer-fold permutation importance")
    ax.grid(axis="x", alpha=.22)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(figure_dir / "ml_feature_importance.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 4.8))
    err = error_profile.copy()
    ax.bar(err["observed_grade_band"].astype(str), err["MAE"], color="#8ca2bd", edgecolor="#24384b")
    ax.set_xlabel("Observed final-grade band (G3)")
    ax.set_ylabel("Out-of-fold mean absolute error")
    ax.set_title("Prediction error varies across observed grade bands")
    ax.grid(axis="y", alpha=.22)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(figure_dir / "ml_oof_error_profile.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def run_advanced_ml(project_root: str | Path) -> dict:
    root = Path(project_root).resolve()
    data_path = root / "data" / "processed" / "student_math_clean.csv"
    data = pd.read_csv(data_path)
    print(f"[ML] Loaded {len(data)} prepared records.", flush=True)
    required = set(FEATURES + ["G3", "row_id"])
    missing = sorted(required.difference(data.columns))
    if missing:
        raise ValueError(f"Prepared dataset is missing required columns: {missing}")
    if data[FEATURES + ["G3"]].isna().any().any():
        raise ValueError("Missing values detected in ML fields; stop rather than silently impute.")
    if not data["G3"].between(0, 20).all():
        raise ValueError("G3 contains values outside the documented 0–20 range.")

    X = data[FEATURES].copy()
    y = data["G3"].astype(float).copy()
    row_ids = data["row_id"].astype(int).to_numpy()
    base_pipeline = _pipeline()
    grids = _parameter_grid()
    outer_cv = KFold(n_splits=5, shuffle=True, random_state=SEED)

    fold_rows: list[dict] = []
    prediction_rows: list[dict] = []
    importance_rows: list[dict] = []
    selected_models: list[str] = []
    selected_depths: list[int | None] = []

    for fold_no, (train_idx, test_idx) in enumerate(outer_cv.split(X, y), start=1):
        print(f"[ML] Outer fold {fold_no}/5: inner model search...", flush=True)
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
        inner_cv = KFold(n_splits=3, shuffle=True, random_state=1000 + fold_no)
        search = GridSearchCV(
            estimator=base_pipeline,
            param_grid=grids,
            scoring="neg_mean_absolute_error",
            cv=inner_cv,
            n_jobs=1,
            refit=True,
            error_score="raise",
        )
        search.fit(X_train, y_train)
        best_model = search.best_estimator_
        selected_name = type(best_model.named_steps["model"]).__name__
        selected_models.append(selected_name)
        selected_params = _clean_params(search.best_params_)
        selected_depths.append(selected_params.get("model__max_depth"))
        prediction = best_model.predict(X_test)
        fold_rows.append({
            "model": "Nested model-family selection",
            "fold": fold_no,
            "selected_estimator": selected_name,
            **_score(y_test.to_numpy(), prediction),
            "inner_cv_best_MAE": float(-search.best_score_),
            "best_parameters": json.dumps(selected_params, ensure_ascii=False),
        })
        for idx, actual, predicted in zip(test_idx, y_test.to_numpy(), prediction):
            prediction_rows.append({
                "row_id": int(row_ids[idx]),
                "fold": fold_no,
                "observed_G3": float(actual),
                "predicted_G3": float(predicted),
                "residual_observed_minus_predicted": float(actual - predicted),
                "absolute_error": float(abs(actual - predicted)),
                "selected_estimator": selected_name,
                "selected_max_depth": selected_params.get("model__max_depth"),
            })

        # Fixed RF and a training-fold-only mean baseline are reference procedures.
        fixed_rf = Pipeline([
            ("preprocess", base_pipeline.named_steps["preprocess"]),
            ("model", RandomForestRegressor(
                n_estimators=100, max_depth=5, min_samples_leaf=5,
                max_features=0.8, random_state=SEED, n_jobs=1,
            )),
        ])
        fixed_rf.fit(X_train, y_train)
        fixed_pred = fixed_rf.predict(X_test)
        fold_rows.append({
            "model": "Fixed Random Forest",
            "fold": fold_no,
            "selected_estimator": "RandomForestRegressor",
            **_score(y_test.to_numpy(), fixed_pred),
            "inner_cv_best_MAE": None,
            "best_parameters": json.dumps({
                "n_estimators": 100, "max_depth": 5,
                "min_samples_leaf": 5, "max_features": 0.8,
            }),
        })

        mean_model = DummyRegressor(strategy="mean").fit(X_train, y_train)
        baseline_pred = mean_model.predict(X_test)
        fold_rows.append({
            "model": "Mean baseline",
            "fold": fold_no,
            "selected_estimator": "DummyRegressor",
            **_score(y_test.to_numpy(), baseline_pred),
            "inner_cv_best_MAE": None,
            "best_parameters": json.dumps({"strategy": "mean"}),
        })

        perm = permutation_importance(
            best_model,
            X_test,
            y_test,
            n_repeats=3,
            random_state=SEED + fold_no,
            scoring="neg_mean_absolute_error",
            n_jobs=1,
        )
        for feature, mean_imp, sd_imp in zip(FEATURES, perm.importances_mean, perm.importances_std):
            importance_rows.append({
                "fold": fold_no,
                "selected_estimator": selected_name,
                "feature": feature,
                "mean_permutation_importance": float(mean_imp),
                "within_fold_sd": float(sd_imp),
            })
        print(f"[ML] Outer fold {fold_no}/5 complete; selected {selected_name}.", flush=True)

    fold_results = pd.DataFrame(fold_rows)
    summary = (
        fold_results.groupby("model", sort=False)
        .agg(
            MAE_mean=("MAE", "mean"), MAE_sd=("MAE", "std"),
            RMSE_mean=("RMSE", "mean"), RMSE_sd=("RMSE", "std"),
            R2_mean=("R2", "mean"), R2_sd=("R2", "std"),
            n_outer_folds=("fold", "nunique"),
        )
        .reset_index()
    )
    summary["evaluation"] = "Nested 5-fold outer CV; 3-fold inner model-family / hyperparameter selection" 

    importance_detail = pd.DataFrame(importance_rows)
    importance_summary = (
        importance_detail.groupby("feature", as_index=False)
        .agg(
            mean_permutation_importance=("mean_permutation_importance", "mean"),
            sd_across_outer_folds=("mean_permutation_importance", "std"),
        )
        .sort_values("mean_permutation_importance", ascending=False)
    )

    oof = pd.DataFrame(prediction_rows).sort_values(["row_id", "fold"])
    # Each student appears once in the held-out predictions for this outer 5-fold split.
    per_student = (
        oof.groupby("row_id", as_index=False)
        .agg(
            observed_G3=("observed_G3", "first"),
            mean_absolute_error=("absolute_error", "mean"),
            mean_squared_error=("residual_observed_minus_predicted", lambda s: float(np.mean(np.square(s)))),
            mean_residual=("residual_observed_minus_predicted", "mean"),
        )
    )
    per_student["observed_grade_band"] = pd.cut(
        per_student["observed_G3"],
        bins=[-0.001, 0.001, 9.999, 14.999, 20.001],
        labels=["0", "1–9", "10–14", "15–20"],
        include_lowest=True,
    ).astype(str)
    error_profile = (
        per_student.groupby("observed_grade_band", observed=False)
        .agg(
            N=("row_id", "size"),
            MAE=("mean_absolute_error", "mean"),
            mean_residual=("mean_residual", "mean"),
            RMSE=("mean_squared_error", lambda s: float(np.sqrt(np.mean(s)))),
        )
        .reset_index()
    )

    # Refit the full inner-CV-selected pipeline on all records for the interactive academic demo.
    # Performance claims are based on outer held-out folds, never this full-data fit.
    final_search = GridSearchCV(
        estimator=base_pipeline,
        param_grid=grids,
        scoring="neg_mean_absolute_error",
        cv=KFold(n_splits=3, shuffle=True, random_state=2026),
        n_jobs=1,
        refit=True,
        error_score="raise",
    )
    print("[ML] Selecting final model on all records...", flush=True)
    final_search.fit(X, y)
    final_model = final_search.best_estimator_
    final_model_name = type(final_model.named_steps["model"]).__name__
    final_params = _clean_params(final_search.best_params_)

    model_dir = root / "models"
    results_dir = root / "results" / "tables"
    model_dir.mkdir(exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)
    model_path = model_dir / "g3_model_selection_pipeline.joblib"
    joblib.dump(final_model, model_path)
    print(f"[ML] Saved final model: {final_model_name}.", flush=True)

    fold_results.to_csv(results_dir / "ml_nested_cv_fold_results.csv", index=False, encoding="utf-8-sig")
    summary.to_csv(results_dir / "ml_nested_cv_summary.csv", index=False, encoding="utf-8-sig")
    # Keep the long-standing project table names aligned with the current authoritative outputs.
    fold_results.to_csv(results_dir / "ml_cv_fold_results.csv", index=False, encoding="utf-8-sig")
    summary.to_csv(results_dir / "ml_model_comparison.csv", index=False, encoding="utf-8-sig")
    oof.to_csv(results_dir / "ml_nested_cv_oof_predictions.csv", index=False, encoding="utf-8-sig")
    importance_detail.to_csv(results_dir / "ml_nested_cv_importance_by_fold.csv", index=False, encoding="utf-8-sig")
    importance_summary.to_csv(results_dir / "ml_nested_cv_importance_summary.csv", index=False, encoding="utf-8-sig")
    importance_detail.to_csv(results_dir / "ml_permutation_importance_by_fold.csv", index=False, encoding="utf-8-sig")
    importance_summary.to_csv(results_dir / "ml_permutation_importance.csv", index=False, encoding="utf-8-sig")
    error_profile.to_csv(results_dir / "ml_nested_cv_error_profile.csv", index=False, encoding="utf-8-sig")
    _make_ml_figures(root, summary, importance_summary, error_profile)
    print("[ML] Saved cross-validation tables and figures.", flush=True)

    # Extend the single dashboard payload with all analytical evidence and QA tables.
    dashboard_path = root / "dashboard" / "data.json"
    payload = json.loads(dashboard_path.read_text(encoding="utf-8"))
    payload["ml_comparison"] = summary.to_dict(orient="records")
    payload["ml_importance"] = importance_summary.to_dict(orient="records")
    # Keep the complete 33-variable mathematics source plus generated row index in the dashboard.
    payload["student_records"] = data.to_dict(orient="records")
    payload.setdefault("meta", {}).setdefault("generated_with", {})["scikit_learn"] = sklearn.__version__
    payload["ml_nested_cv"] = {
        "outer_method": "5-fold shuffled KFold (single repeat; seed 42)",
        "inner_method": "3-fold shuffled KFold for model-family and hyperparameter selection",
        "primary_metric": "MAE (lower is better)",
        "primary_procedure": "Nested model-family selection",
        "sensitivity_procedures": ["Fixed Random Forest", "Mean baseline"],
        "outer_fold_count": 5,
        "outer_repeats": 1,
        "prediction_repeats_per_student": 1,
        "inner_fold_count": 3,
        "selected_models_by_fold": [
            {"fold": int(i + 1), "model": name}
            for i, name in enumerate(selected_models)
        ],
        "selection_frequency": [
            {"model": str(name), "folds_selected": int(count), "share_percent": float(count / len(selected_models) * 100)}
            for name, count in pd.Series(selected_models).value_counts().items()
        ],
        "tree_depth_selection_frequency": [
            {"max_depth": int(depth), "folds_selected": int(count), "share_percent": float(count / len([x for x in selected_depths if x is not None]) * 100)}
            for depth, count in pd.Series([x for x in selected_depths if x is not None]).value_counts().sort_index().items()
        ],
        "tree_depth_selected_by_fold": [
            {"fold": int(i + 1), "max_depth": int(depth) if depth is not None else None}
            for i, depth in enumerate(selected_depths)
        ],
        "final_model_name": final_model_name,
        "primary_procedure": "Nested model-family selection",
        "final_model_parameters": final_params,
        "final_inner_cv_best_mae": float(-final_search.best_score_),
        "fold_results": fold_results.to_dict(orient="records"),
        "error_profile": error_profile.to_dict(orient="records"),
        "oof_predictions": oof.to_dict(orient="records"),
    }
    payload["ml_model"] = {
        "name": final_model_name,
        "target": "G3",
        "features": FEATURES,
        "parameters": final_params,
        "validation": "Nested 5-fold outer CV with 3-fold inner model-family and hyperparameter selection",
        "gender_excluded": True,
        "prior_grades_excluded": True,
        "artifact": "models/g3_model_selection_pipeline.joblib",
    }
    payload.setdefault("kpis", {})["ml_selected_mae"] = float(
        summary.loc[summary["model"] == "Nested model-family selection", "MAE_mean"].iloc[0]
    )
    payload["kpis"]["ml_selected_rmse"] = float(
        summary.loc[summary["model"] == "Nested model-family selection", "RMSE_mean"].iloc[0]
    )
    payload["kpis"]["ml_selected_r2"] = float(
        summary.loc[summary["model"] == "Nested model-family selection", "R2_mean"].iloc[0]
    )

    table_map = {
        "data_quality_checks": "data_quality_checks.csv",
        "studytime_tests": "studytime_tests.csv",
        "absences_correlations": "absences_correlations.csv",
        "gender_tests": "gender_tests.csv",
        "failures_tests": "failures_tests.csv",
        "failures_posthoc": "failures_dunn_posthoc.csv",
        "primary_hypotheses": "primary_hypotheses_holm.csv",
        "regression_diagnostics": "regression_diagnostics.csv",
        "regression_vif": "regression_vif.csv",
        "regression_terms_holm": "regression_terms_holm.csv",
        "regression_reference_categories": "regression_reference_categories.csv",
        "sample_profile": "sample_profile.csv",
        "gender_profile": "gender_profile.csv",
        "school_profile": "school_profile.csv",
        "g3_descriptive_statistics": "g3_descriptive_statistics.csv",
        "g3_frequency_distribution": "g3_frequency_distribution.csv",
        "studytime_summary": "studytime_summary.csv",
        "absences_summary": "absences_summary.csv",
        "gender_summary": "gender_summary.csv",
        "failures_summary": "failures_summary.csv",
        "iqr_outlier_assessment": "iqr_outlier_assessment.csv",
        "failures_shapiro_by_group": "failures_shapiro_by_group.csv",
    }
    for key, filename in table_map.items():
        path = results_dir / filename
        if path.is_file():
            records = pd.read_csv(path).replace({np.nan: None}).to_dict(orient="records")
            payload[key] = _json_safe(records)

    payload["data_dictionary"] = [
        {"variable": "school", "type": "Nominal category", "meaning": "School code: GP (Gabriel Pereira) or MS (Mousinho da Silveira)."},
        {"variable": "gender", "type": "Nominal category", "meaning": "Original source field sex, renamed gender; F or M."},
        {"variable": "age", "type": "Numeric", "meaning": "Student age in years."},
        {"variable": "address", "type": "Nominal category", "meaning": "Home area: U (urban) or R (rural)."},
        {"variable": "famsize", "type": "Nominal category", "meaning": "Family size: LE3 (three or fewer) or GT3 (more than three)."},
        {"variable": "Pstatus", "type": "Nominal category", "meaning": "Parents' cohabitation status: T (together) or A (apart)."},
        {"variable": "Medu", "type": "Ordinal category", "meaning": "Mother's education level, coded 0 (none) to 4 (higher education)."},
        {"variable": "Fedu", "type": "Ordinal category", "meaning": "Father's education level, coded 0 (none) to 4 (higher education)."},
        {"variable": "Mjob", "type": "Nominal category", "meaning": "Mother's job category: teacher, health, services, at_home, or other."},
        {"variable": "Fjob", "type": "Nominal category", "meaning": "Father's job category: teacher, health, services, at_home, or other."},
        {"variable": "reason", "type": "Nominal category", "meaning": "Reported reason for choosing the school: course, home, reputation, or other."},
        {"variable": "guardian", "type": "Nominal category", "meaning": "Student's recorded guardian: mother, father, or other."},
        {"variable": "traveltime", "type": "Ordinal category", "meaning": "Home-to-school travel-time band: <15 min, 15–30 min, 30–60 min, or >60 min."},
        {"variable": "studytime", "type": "Ordinal category", "meaning": "Weekly study-time band: <2h, 2–5h, 5–10h, or >10h."},
        {"variable": "failures", "type": "Categorical count", "meaning": "Previous class failures; 0, 1, 2, or 3 (3 represents three or more)."},
        {"variable": "schoolsup", "type": "Binary category", "meaning": "Whether extra educational school support is recorded (yes/no)."},
        {"variable": "famsup", "type": "Binary category", "meaning": "Whether family educational support is recorded (yes/no)."},
        {"variable": "paid", "type": "Binary category", "meaning": "Whether paid extra mathematics classes are recorded (yes/no)."},
        {"variable": "activities", "type": "Binary category", "meaning": "Whether extracurricular activities are recorded (yes/no)."},
        {"variable": "nursery", "type": "Binary category", "meaning": "Whether the student attended nursery school (yes/no)."},
        {"variable": "higher", "type": "Binary category", "meaning": "Whether the student wants to pursue higher education (yes/no)."},
        {"variable": "internet", "type": "Binary category", "meaning": "Whether internet access at home is recorded (yes/no)."},
        {"variable": "romantic", "type": "Binary category", "meaning": "Whether a romantic relationship is recorded (yes/no)."},
        {"variable": "famrel", "type": "Ordinal score", "meaning": "Self-reported family relationship quality, 1 (very bad) to 5 (excellent)."},
        {"variable": "freetime", "type": "Ordinal score", "meaning": "Self-reported free time after school, 1 (very low) to 5 (very high)."},
        {"variable": "goout", "type": "Ordinal score", "meaning": "Self-reported frequency of going out with friends, 1 (very low) to 5 (very high)."},
        {"variable": "Dalc", "type": "Ordinal score", "meaning": "Self-reported workday alcohol-consumption level, 1 (very low) to 5 (very high)."},
        {"variable": "Walc", "type": "Ordinal score", "meaning": "Self-reported weekend alcohol-consumption level, 1 (very low) to 5 (very high)."},
        {"variable": "health", "type": "Ordinal score", "meaning": "Self-reported current health status, 1 (very bad) to 5 (very good)."},
        {"variable": "absences", "type": "Numeric count", "meaning": "Number of school absences recorded in the source."},
        {"variable": "G1", "type": "Prior grade", "meaning": "First-period grade (0–20); excluded from primary regression and ML to avoid prior-grade leakage."},
        {"variable": "G2", "type": "Prior grade", "meaning": "Second-period grade (0–20); excluded from primary regression and ML to avoid prior-grade leakage."},
        {"variable": "G3", "type": "Outcome", "meaning": "Final mathematics grade (0–20); target for the primary analysis and exploratory ML model."},
        {"variable": "row_id", "type": "Administrative index", "meaning": "Sequential row index added during preparation; not a real student identifier and never a predictor."},
    ]
    payload["dashboard_notes"] = {
        "filter_scope": "Global filters update descriptive KPIs, charts and the student explorer only.",
        "inferential_scope": "P-values, Holm adjustments, regression coefficients and diagnostics refer to the full N=395 sample and do not change with dashboard filters.",
        "ml_scope": "Nested outer-fold metrics are full-sample validation evidence and do not change with dashboard filters.",
        "prediction_scope": "The live prediction tool is a hypothetical academic demonstration, not an individual student assessment tool.",
        "data_scope": "UCI Student Performance mathematics file; 395 records from two Portuguese secondary schools in 2005–2006.",
    }
    payload["project_overview"] = {
        "title": "Factors Associated with Mathematics Achievement among Secondary School Students",
        "research_question": "Which selected student-background and study-related factors are associated with final mathematics grade (G3) in the UCI Student Performance mathematics dataset?",
        "background": "The mathematics file contains 395 records from two Portuguese secondary schools in 2005–2006, with 33 original variables. G3 is the final mathematics grade on a 0–20 scale.",
        "objectives": [
            "Describe the distribution of final mathematics grades (G3).",
            "Test whether G3 differs across weekly study-time categories.",
            "Assess the association between recorded absences and G3.",
            "Compare G3 across the F and M categories recorded in the source dataset.",
            "Compare G3 across previous-failure categories.",
            "Estimate adjusted associations using multiple linear regression with HC3-robust inference.",
            "Evaluate exploratory ML model selection against a mean-only baseline using nested cross-validation.",
        ],
    }
    team_path = root / "team" / "TEAM_ROLES.csv"
    if team_path.is_file():
        team = pd.read_csv(team_path, encoding="utf-8-sig").replace({np.nan: None})
        payload["team_roles"] = team.to_dict(orient="records")
    else:
        payload["team_roles"] = []

    payload["references"] = [
        {"citation": "Cortez, P. (2008). Student Performance [Dataset]. UCI Machine Learning Repository.", "url": "https://doi.org/10.24432/C5TG7T"},
        {"citation": "Cortez, P., & Silva, A. (2008). Using data mining to predict secondary school student performance. FUBUTEC 2008.", "url": "https://archive.ics.uci.edu/dataset/320/student+performance"},
    ]
    payload["methodology_summary"] = [
        "Descriptive statistics retain all 395 mathematics records and all recorded zero grades.",
        "Studytime is treated as a four-level category; the planned one-way ANOVA is reported with Welch ANOVA and Kruskal–Wallis sensitivity checks.",
        "Absences use Spearman correlation as the primary association test; Pearson is a sensitivity check.",
        "Gender uses Welch's independent-samples t-test with Mann–Whitney sensitivity; the four primary bivariate tests use Holm correction.",
        "Previous failures use Kruskal–Wallis and Dunn post-hoc comparisons with Holm adjustment.",
        "Multiple OLS regression reports HC3-robust standard errors and confidence intervals; coefficients are conditional associations, not causal effects.",
        "Machine learning uses nested 5-fold outer and 3-fold inner cross-validation; MAE is the model-selection metric.",
        "G1, G2, gender and row_id are excluded from the primary ML inputs; no external validation dataset is available.",
    ]
    dashboard_path.write_text(json.dumps(_json_safe(payload), ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")
    print("[ML] Updated dashboard evidence payload.", flush=True)

    # Record the actual environment and the new model-validation design.
    env_path = root / "environment.json"
    env = json.loads(env_path.read_text(encoding="utf-8")) if env_path.exists() else {}
    env["advanced_ml_validation"] = "Nested 5-fold outer KFold; 3-fold inner GridSearchCV across Ridge, Random Forest and Extra Trees; MAE selection"
    env["selected_ml_model"] = final_model_name
    env["selected_ml_parameters"] = final_params
    env["scikit_learn"] = sklearn.__version__
    env_path.write_text(json.dumps(env, ensure_ascii=False, indent=2), encoding="utf-8")

    selected_row = summary.loc[summary["model"] == "Nested model-family selection"].iloc[0]
    fixed_row = summary.loc[summary["model"] == "Fixed Random Forest"].iloc[0]
    baseline_row = summary.loc[summary["model"] == "Mean baseline"].iloc[0]
    relative_improvement = (baseline_row.MAE_mean - selected_row.MAE_mean) / baseline_row.MAE_mean * 100
    model_card = f"""# Model Card — Nested-CV Selected G3 Prediction Model

## Intended use
Academic demonstration only. This model estimates final mathematics grade (G3) from a limited set of background and study-related fields. It is not validated for real student assessment, placement, intervention, early-warning or other high-stakes decisions.

## Target and inputs
- Target: `G3`, final mathematics grade (0–20).
- Inputs: `{', '.join(FEATURES)}`.
- `G1`, `G2`, `gender`, and `row_id` are excluded from the primary model.
- The source does not provide enough temporal detail to prove that every input would be available before the final grade; this is retrospective exploratory prediction, not a validated early-warning system.

## Model selection
A compact search compared Ridge, Random Forest, and Extra Trees. The inner 3-fold CV selected model family and hyperparameters by MAE. Random Forest was selected in {pd.Series(selected_models).value_counts().get('RandomForestRegressor', 0)} of 5 outer folds. The final fitted model selected on all records is `{final_model_name}`.

Best full-data search parameters:

```json
{json.dumps(final_params, indent=2, ensure_ascii=False)}
```

## Validation design
- Outer validation: shuffled 5-fold KFold, seed 42.
- Inner selection: shuffled 3-fold KFold, fold-specific seeds.
- Primary metric: MAE; RMSE and R² are secondary.
- The outer test folds evaluate the complete inner model-selection procedure.
- Fold standard deviations describe variation across the five outer folds; they are not confidence intervals.

| Procedure | MAE | RMSE | R² |
|---|---:|---:|---:|
| Nested model-family selection (primary) | {selected_row.MAE_mean:.3f} ± {selected_row.MAE_sd:.3f} | {selected_row.RMSE_mean:.3f} ± {selected_row.RMSE_sd:.3f} | {selected_row.R2_mean:.3f} ± {selected_row.R2_sd:.3f} |
| Fixed Random Forest reference | {fixed_row.MAE_mean:.3f} ± {fixed_row.MAE_sd:.3f} | {fixed_row.RMSE_mean:.3f} ± {fixed_row.RMSE_sd:.3f} | {fixed_row.R2_mean:.3f} ± {fixed_row.R2_sd:.3f} |
| Mean baseline | {baseline_row.MAE_mean:.3f} ± {baseline_row.MAE_sd:.3f} | {baseline_row.RMSE_mean:.3f} ± {baseline_row.RMSE_sd:.3f} | {baseline_row.R2_mean:.3f} ± {baseline_row.R2_sd:.3f} |

MAE improvement over mean baseline: {relative_improvement:.1f}% on the nested outer folds. This is a modest exploratory improvement, not proof of operational usefulness.

## Model stability
Selected estimator by outer fold: {', '.join(selected_models)}. Tree-depth choices from the selected outer-fold estimators: {', '.join(str(x) for x in selected_depths)}. With five outer folds, selection frequency is a rough stability diagnostic, not a population probability.

## Limitations
- Only 395 records from two Portuguese secondary schools in 2005–2006.
- No independent school, year, or prospective validation set is available.
- Outer-fold standard deviations are not confidence intervals.
- Prediction errors remain several grade points.
- Some input variables may be measured during the same period as the outcome; temporal availability is not established.
- Permutation importance is predictive, not causal.
- Do not use predictions to make decisions about individual students.
"""
    (model_dir / "MODEL_CARD.md").write_text(model_card, encoding="utf-8")

    return {
        "summary": summary,
        "selected_models": selected_models,
        "final_model_name": final_model_name,
        "final_parameters": final_params,
        "model_path": str(model_path),
    }
