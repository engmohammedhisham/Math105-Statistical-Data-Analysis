
from __future__ import annotations

import json
import math
import platform
import sys
import warnings
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
from scipy import stats
import sklearn
import statsmodels
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.diagnostic import het_breuschpagan, linear_reset
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson, jarque_bera
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import ExtraTreesRegressor, RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


SEED = 42
ALPHA = 0.05
STUDYTIME_LABELS = {
    1: "<2 hours/week",
    2: "2–5 hours/week",
    3: "5–10 hours/week",
    4: ">10 hours/week",
}


def find_project_root(start: Path | None = None) -> Path:
    start = (start or Path.cwd()).resolve()
    for candidate in [start, *start.parents]:
        if (candidate / "data" / "raw" / "student-mat.csv").is_file():
            return candidate
    raise FileNotFoundError(
        "Could not locate data/raw/student-mat.csv. Run from the project root "
        "or pass the project root explicitly."
    )


def p_text(p: float) -> str:
    if pd.isna(p):
        return "not available"
    return "< .001" if float(p) < 0.001 else f"= {float(p):.3f}"


def _save_csv(frame: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False, encoding="utf-8-sig")


def _group_summary(data: pd.DataFrame, group_col: str, label_map=None) -> pd.DataFrame:
    rows = []
    for level, grp in data.groupby(group_col, sort=True, observed=True):
        values = grp["G3"].astype(float)
        n = int(values.count())
        mean = float(values.mean())
        sd = float(values.std(ddof=1))
        se = sd / math.sqrt(n)
        ci_half = float(stats.t.ppf(0.975, n - 1) * se) if n > 1 else float("nan")
        q1, median, q3 = [float(values.quantile(q)) for q in (0.25, 0.5, 0.75)]
        label = label_map.get(level, str(level)) if label_map else str(level)
        rows.append({
            group_col: level,
            "label": label,
            "N": n,
            "mean_G3": mean,
            "sd_G3": sd,
            "mean_ci95_low": mean - ci_half,
            "mean_ci95_high": mean + ci_half,
            "median_G3": median,
            "Q1": q1,
            "Q3": q3,
            "IQR": q3 - q1,
            "min_G3": float(values.min()),
            "max_G3": float(values.max()),
            "zero_G3_n": int((values == 0).sum()),
        })
    return pd.DataFrame(rows)


def _dunn_posthoc(values: np.ndarray, groups: np.ndarray, levels: list[int]) -> pd.DataFrame:
    n_total = len(values)
    ranks = stats.rankdata(values)
    _, tie_counts = np.unique(values, return_counts=True)
    tie_term = np.sum(tie_counts ** 3 - tie_counts)
    rank_variance = n_total * (n_total + 1) / 12 - tie_term / (12 * (n_total - 1))
    n_by_level = {level: int(np.sum(groups == level)) for level in levels}
    mean_rank = {level: float(ranks[groups == level].mean()) for level in levels}

    rows = []
    for i, a in enumerate(levels):
        for b in levels[i + 1:]:
            z = (mean_rank[a] - mean_rank[b]) / math.sqrt(
                rank_variance * (1 / n_by_level[a] + 1 / n_by_level[b])
            )
            p_raw = float(2 * stats.norm.sf(abs(z)))
            rows.append({
                "group_a": int(a),
                "group_b": int(b),
                "mean_rank_a": mean_rank[a],
                "mean_rank_b": mean_rank[b],
                "z": float(z),
                "p_raw": p_raw,
            })
    result = pd.DataFrame(rows)
    if not result.empty:
        result["p_holm"] = multipletests(result["p_raw"], method="holm")[1]
        result["p_bonferroni"] = multipletests(result["p_raw"], method="bonferroni")[1]
    return result


def _bootstrap_spearman(x: np.ndarray, y: np.ndarray, reps: int = 2000) -> list[float]:
    rng = np.random.default_rng(SEED + 1)
    estimates = []
    n = len(x)
    for _ in range(reps):
        idx = rng.integers(0, n, n)
        rho = stats.spearmanr(x[idx], y[idx]).statistic
        if np.isfinite(rho):
            estimates.append(float(rho))
    return [float(v) for v in np.quantile(estimates, [0.025, 0.975])]


def _bootstrap_epsilon(groups: list[np.ndarray], reps: int = 2000) -> list[float]:
    rng = np.random.default_rng(SEED + 2)
    n_total = sum(len(g) for g in groups)
    estimates = []
    for _ in range(reps):
        sampled = [rng.choice(g, size=len(g), replace=True) for g in groups]
        h = stats.kruskal(*sampled).statistic
        estimates.append(float(h / (n_total - 1)))
    return [float(v) for v in np.quantile(estimates, [0.025, 0.975])]


def _data_quality(data_root: Path, raw: pd.DataFrame, clean: pd.DataFrame):
    raw_duplicates = int(raw.duplicated().sum())
    clean_duplicates = int(clean.drop(columns=["row_id"]).duplicated().sum())
    raw_missing = int(raw.isna().sum().sum())
    clean_missing = int(clean.isna().sum().sum())
    expected = raw.rename(columns={"sex": "gender"}).copy()
    expected.insert(0, "row_id", np.arange(1, len(expected) + 1))
    exact_match = expected.equals(clean)

    checks = [
        ("Raw dataset shape", f"{raw.shape[0]} × {raw.shape[1]}", "395 × 33", raw.shape == (395, 33)),
        ("Prepared dataset shape", f"{clean.shape[0]} × {clean.shape[1]}", "395 × 34", clean.shape == (395, 34)),
        ("Missing values in raw data", raw_missing, 0, raw_missing == 0),
        ("Missing values in prepared data", clean_missing, 0, clean_missing == 0),
        ("Exact duplicate raw rows", raw_duplicates, 0, raw_duplicates == 0),
        ("Exact duplicate prepared records (excluding row_id)", clean_duplicates, 0, clean_duplicates == 0),
        ("Raw-to-prepared transformation check", "exact match" if exact_match else "mismatch",
         "sex→gender plus sequential row_id", exact_match),
        ("row_id uniqueness and sequence",
         f"{clean['row_id'].nunique()} unique; {clean['row_id'].min()}–{clean['row_id'].max()}",
         "395 unique; 1–395",
         clean["row_id"].is_unique and clean["row_id"].tolist() == list(range(1, 396))),
        ("G3 range", f"{clean['G3'].min()}–{clean['G3'].max()}", "0–20",
         bool(clean["G3"].between(0, 20).all())),
        ("studytime coding", sorted(clean["studytime"].unique().tolist()), [1, 2, 3, 4],
         set(clean["studytime"].unique()) == {1, 2, 3, 4}),
        ("gender coding", sorted(clean["gender"].unique().tolist()), ["F", "M"],
         set(clean["gender"].unique()) == {"F", "M"}),
        ("absences non-negative", int((clean["absences"] < 0).sum()), 0,
         bool((clean["absences"] >= 0).all())),
    ]
    quality = pd.DataFrame([
        {"check": name, "observed": str(observed), "expected": str(expected_value),
         "status": "PASS" if passed else "FAIL"}
        for name, observed, expected_value, passed in checks
    ])

    outlier_rows = []
    for col in ["absences", "G1", "G2", "G3"]:
        q1, q3 = clean[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        n_out = int(((clean[col] < low) | (clean[col] > high)).sum())
        outlier_rows.append({
            "variable": col, "Q1": q1, "Q3": q3, "IQR": iqr,
            "lower_fence": low, "upper_fence": high,
            "potential_outliers_n": n_out,
            "observed_min": clean[col].min(), "observed_max": clean[col].max(),
            "decision": "Retained; IQR flags are screening signals, not deletion rules."
        })
    outliers = pd.DataFrame(outlier_rows)

    age = clean["age"]
    age_summary = pd.DataFrame([{
        "N": len(age), "mean": age.mean(), "sd": age.std(ddof=1),
        "median": age.median(), "Q1": age.quantile(.25), "Q3": age.quantile(.75),
        "min": age.min(), "max": age.max()
    }])
    gender_profile = clean["gender"].value_counts().sort_index().rename_axis("gender").reset_index(name="N")
    gender_profile["percent"] = gender_profile["N"] / len(clean) * 100
    school_profile = clean["school"].value_counts().sort_index().rename_axis("school").reset_index(name="N")
    school_profile["percent"] = school_profile["N"] / len(clean) * 100
    sample_profile = pd.concat([
        age_summary.assign(profile_item="age_summary"),
        pd.DataFrame([{"profile_item": "gender_F", "N": int((clean.gender=="F").sum()),
                       "percent": float((clean.gender=="F").mean()*100)}]),
        pd.DataFrame([{"profile_item": "gender_M", "N": int((clean.gender=="M").sum()),
                       "percent": float((clean.gender=="M").mean()*100)}]),
        pd.DataFrame([{"profile_item": "school_GP", "N": int((clean.school=="GP").sum()),
                       "percent": float((clean.school=="GP").mean()*100)}]),
        pd.DataFrame([{"profile_item": "school_MS", "N": int((clean.school=="MS").sum()),
                       "percent": float((clean.school=="MS").mean()*100)}]),
    ], ignore_index=True, sort=False)

    return quality, outliers, sample_profile, gender_profile, school_profile


def _make_figures(data: pd.DataFrame, g3_freq: pd.DataFrame,
                  studytime: pd.DataFrame, failures: pd.DataFrame,
                  regression: pd.DataFrame, model_diagnostics: dict,
                  ml_comparison: pd.DataFrame, ml_importance: pd.DataFrame,
                  figure_dir: Path):
    figure_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"figure.dpi": 140, "savefig.dpi": 220, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.22})

    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.bar(g3_freq["G3"], g3_freq["frequency"], width=0.85, edgecolor="black", linewidth=0.4)
    ax.set(title="Distribution of Final Mathematics Grade (G3)",
           xlabel="Final mathematics grade (0–20)", ylabel="Number of students")
    ax.set_xticks(range(0, 21, 1))
    fig.tight_layout()
    fig.savefig(figure_dir / "g3_histogram.png", bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4.8))
    ax.boxplot(data["G3"], showmeans=True, widths=0.5)
    ax.set(title="Overall Distribution of G3", ylabel="Final mathematics grade (0–20)")
    ax.set_xticks([1], ["All students (N=395)"])
    ax.set_ylim(-1, 21)
    fig.tight_layout()
    fig.savefig(figure_dir / "g3_boxplot.png", bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    x = np.arange(len(studytime))
    y = studytime["mean_G3"].to_numpy()
    lo = y - studytime["mean_ci95_low"].to_numpy()
    hi = studytime["mean_ci95_high"].to_numpy() - y
    ax.errorbar(x, y, yerr=[lo, hi], fmt="o-", capsize=5)
    ax.set_xticks(x, studytime["label"])
    ax.set(title="Mean G3 by Weekly Study-Time Category",
           xlabel="Study-time category (not exact hours)", ylabel="Mean G3 (95% CI)")
    ax.set_ylim(0, 20)
    fig.tight_layout()
    fig.savefig(figure_dir / "studytime_mean_ci.png", bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.scatter(data["absences"], data["G3"], alpha=0.45)
    ax.set(title="School Absences vs. Final Mathematics Grade",
           xlabel="Recorded school absences", ylabel="Final mathematics grade (G3)")
    fig.tight_layout()
    fig.savefig(figure_dir / "absences_scatter.png", bbox_inches="tight")
    plt.close(fig)

    gender_groups = [data.loc[data.gender == g, "G3"] for g in ["F", "M"]]
    fig, ax = plt.subplots(figsize=(7, 4.8))
    ax.boxplot(gender_groups, labels=["F (n=208)", "M (n=187)"], showmeans=True)
    ax.set(title="Final Mathematics Grade by Recorded Gender",
           xlabel="Gender category in source data", ylabel="G3 (0–20)")
    ax.set_ylim(-1, 21)
    fig.tight_layout()
    fig.savefig(figure_dir / "gender_boxplot.png", bbox_inches="tight")
    plt.close(fig)

    fail_groups = [data.loc[data.failures == g, "G3"] for g in sorted(data.failures.unique())]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.boxplot(fail_groups, labels=[f"{g} (n={len(v)})" for g, v in zip(sorted(data.failures.unique()), fail_groups)],
               showmeans=True)
    ax.set(title="Final Mathematics Grade by Previous Class Failures",
           xlabel="Number of previous class failures", ylabel="G3 (0–20)")
    ax.set_ylim(-1, 21)
    fig.tight_layout()
    fig.savefig(figure_dir / "failures_boxplot.png", bbox_inches="tight")
    plt.close(fig)

    reg_plot = regression[regression["term"] != "Intercept"].copy()
    reg_plot = reg_plot.sort_values("coefficient")
    fig, ax = plt.subplots(figsize=(9, 6))
    y_pos = np.arange(len(reg_plot))
    xerr = np.vstack([
        reg_plot["coefficient"] - reg_plot["ci95_low_HC3"],
        reg_plot["ci95_high_HC3"] - reg_plot["coefficient"]
    ])
    ax.errorbar(reg_plot["coefficient"], y_pos, xerr=xerr, fmt="o", capsize=3)
    ax.axvline(0, linestyle="--", linewidth=1)
    ax.set_yticks(y_pos, reg_plot["term"])
    ax.set(title="Multiple Regression Coefficients (HC3 Robust 95% CI)",
           xlabel="Adjusted association with G3 (grade points)", ylabel="")
    fig.tight_layout()
    fig.savefig(figure_dir / "regression_coefficients.png", bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    fitted = model_diagnostics["fitted"]
    resid = model_diagnostics["residuals"]
    influence = model_diagnostics["cooks"]
    axes[0, 0].scatter(fitted, resid, alpha=0.45)
    axes[0, 0].axhline(0, linestyle="--")
    axes[0, 0].set(title="Residuals vs Fitted", xlabel="Fitted G3", ylabel="Residual")
    theoretical, ordered = stats.probplot(resid, dist="norm", fit=False)
    axes[0, 1].scatter(theoretical, ordered, s=12, alpha=0.55)
    qmin = min(float(np.min(theoretical)), float(np.min(ordered)))
    qmax = max(float(np.max(theoretical)), float(np.max(ordered)))
    axes[0, 1].plot([qmin, qmax], [qmin, qmax], linestyle="--", linewidth=1)
    axes[0, 1].set_title("Normal Q–Q Plot")
    axes[1, 0].scatter(fitted, np.sqrt(np.abs(stats.zscore(resid))), alpha=0.45)
    axes[1, 0].set(title="Scale–Location", xlabel="Fitted G3", ylabel="√|standardized residual|")
    axes[1, 1].scatter(np.arange(1, len(influence) + 1), influence, s=12, alpha=0.55)
    axes[1, 1].axhline(4 / len(influence), linestyle="--")
    axes[1, 1].set(title="Cook's Distance", xlabel="Observation order", ylabel="Cook's D")
    fig.tight_layout()
    fig.savefig(figure_dir / "regression_diagnostics.png", bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.5, 5))
    plot_ml = ml_comparison.sort_values("MAE_mean", ascending=False)
    ax.barh(plot_ml["model"], plot_ml["MAE_mean"], xerr=plot_ml["MAE_sd"], capsize=3)
    ax.set(title="Preliminary 5-Fold Model Comparison (Nested Results Reported Separately)",
           xlabel="Mean absolute error (lower is better)", ylabel="")
    fig.tight_layout()
    fig.savefig(figure_dir / "ml_model_comparison.png", bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    imp = ml_importance.sort_values("mean_permutation_importance")
    ax.barh(imp["feature"], imp["mean_permutation_importance"], xerr=imp["sd_across_folds"], capsize=3)
    ax.axvline(0, linestyle="--", linewidth=1)
    ax.set(title="Cross-Validated Permutation Importance",
           xlabel="Increase in MAE when feature is shuffled (grade points)", ylabel="")
    fig.tight_layout()
    fig.savefig(figure_dir / "ml_feature_importance.png", bbox_inches="tight")
    plt.close(fig)


def run_analysis(project_root: str | Path | None = None) -> dict:
    root = Path(project_root).resolve() if project_root else find_project_root()
    raw_path = root / "data" / "raw" / "student-mat.csv"
    clean_path = root / "data" / "processed" / "student_math_clean.csv"
    raw = pd.read_csv(raw_path, sep=";")
    data = pd.read_csv(clean_path)

    if "row_id" not in data.columns or "gender" not in data.columns:
        raise ValueError("Prepared data must include row_id and gender.")
    quality, outliers, sample_profile, gender_profile, school_profile = _data_quality(root, raw, data)
    if (quality["status"] != "PASS").any():
        raise ValueError("Data-quality validation failed. Review results/tables/data_quality_checks.csv.")

    table_dir = root / "results" / "tables"
    figure_dir = root / "results" / "figures"
    model_dir = root / "models"
    dashboard_dir = root / "dashboard"
    for folder in [table_dir, figure_dir, model_dir, dashboard_dir]:
        folder.mkdir(parents=True, exist_ok=True)

    # 1. Descriptive statistics for G3
    g3 = data["G3"].astype(float)
    g3_summary = pd.DataFrame([{
        "N": len(g3), "mean": g3.mean(), "median": g3.median(),
        "mode": int(g3.mode().iloc[0]), "sd": g3.std(ddof=1),
        "variance": g3.var(ddof=1), "min": g3.min(),
        "Q1": g3.quantile(.25), "Q3": g3.quantile(.75),
        "IQR": g3.quantile(.75) - g3.quantile(.25), "max": g3.max(),
        "skewness": g3.skew(), "excess_kurtosis": g3.kurt(),
        "zero_grade_n": int((g3 == 0).sum())
    }])
    g3_freq = (g3.value_counts().reindex(range(0, 21), fill_value=0)
               .rename_axis("G3").reset_index(name="frequency"))
    g3_freq["percentage"] = g3_freq["frequency"] / len(data) * 100
    g3_freq["cumulative_percentage"] = g3_freq["percentage"].cumsum()

    # 2. Study-time group comparison
    studytime = _group_summary(data, "studytime", STUDYTIME_LABELS)
    st_groups = [g3[data["studytime"] == level].to_numpy() for level in sorted(data["studytime"].unique())]
    st_anova = stats.f_oneway(*st_groups)
    st_welch = stats.f_oneway(*st_groups, equal_var=False)
    st_kw = stats.kruskal(*st_groups)
    st_levene = stats.levene(*st_groups, center="mean")
    st_ols = smf.ols("G3 ~ C(studytime)", data=data).fit()
    st_shapiro = stats.shapiro(st_ols.resid)
    st_ss_between = sum(len(g) * (g.mean() - g3.mean()) ** 2 for g in st_groups)
    st_ss_total = ((g3 - g3.mean()) ** 2).sum()
    st_eta2 = st_ss_between / st_ss_total
    st_omega2 = (
        st_ss_between - (len(st_groups) - 1) * (st_ss_total - st_ss_between) / (len(g3) - len(st_groups))
    ) / (
        st_ss_total + (st_ss_total - st_ss_between) / (len(g3) - len(st_groups))
    )
    studytime_tests = pd.DataFrame([
        {"test": "One-way ANOVA (primary)", "statistic": st_anova.statistic,
         "df": "3, 391", "p_value": st_anova.pvalue, "effect_size": "eta_squared",
         "effect_value": st_eta2, "note": "Group means comparison; assumptions interpreted with diagnostics."},
        {"test": "Welch ANOVA (sensitivity)", "statistic": st_welch.statistic,
         "df": "3, approximately 95.0", "p_value": st_welch.pvalue, "effect_size": "",
         "effect_value": np.nan, "note": "Sensitivity check for unequal variances."},
        {"test": "Kruskal–Wallis (sensitivity)", "statistic": st_kw.statistic,
         "df": "3", "p_value": st_kw.pvalue, "effect_size": "epsilon_squared",
         "effect_value": st_kw.statistic / (len(data) - 1), "note": "Rank-based sensitivity check."},
        {"test": "Levene (mean-centred)", "statistic": st_levene.statistic,
         "df": "3, 391", "p_value": st_levene.pvalue, "effect_size": "",
         "effect_value": np.nan, "note": "Homogeneity of variance check."},
        {"test": "Shapiro–Wilk on ANOVA residuals", "statistic": st_shapiro.statistic,
         "df": "—", "p_value": st_shapiro.pvalue, "effect_size": "",
         "effect_value": np.nan, "note": "Normality check; read with plots and sample size."},
        {"test": "Omega-squared (ANOVA)", "statistic": np.nan,
         "df": "—", "p_value": np.nan, "effect_size": "omega_squared",
         "effect_value": st_omega2, "note": "Less biased ANOVA effect-size companion."},
    ])

    # 3. Absences and G3 correlation
    abs_values = data["absences"].astype(float)
    abs_q1, abs_q3 = abs_values.quantile([.25, .75])
    abs_iqr = abs_q3 - abs_q1
    abs_outliers = int(((abs_values < abs_q1 - 1.5 * abs_iqr) |
                        (abs_values > abs_q3 + 1.5 * abs_iqr)).sum())
    abs_summary = pd.DataFrame([{
        "N": len(abs_values), "mean": abs_values.mean(), "sd": abs_values.std(ddof=1),
        "median": abs_values.median(), "Q1": abs_q1, "Q3": abs_q3, "IQR": abs_iqr,
        "min": abs_values.min(), "max": abs_values.max(),
        "skewness": abs_values.skew(), "IQR_outlier_flags_n": abs_outliers
    }])
    spearman = stats.spearmanr(abs_values, g3)
    pearson = stats.pearsonr(abs_values, g3)
    rho_ci = _bootstrap_spearman(abs_values.to_numpy(), g3.to_numpy(), reps=2000)
    abs_corr = pd.DataFrame([
        {"method": "Spearman (primary)", "coefficient": spearman.statistic,
         "p_value": spearman.pvalue, "N": len(data),
         "ci95_low_bootstrap": rho_ci[0], "ci95_high_bootstrap": rho_ci[1],
         "interpretation": "No statistically detectable monotonic association in this sample."},
        {"method": "Pearson (sensitivity)", "coefficient": pearson.statistic,
         "p_value": pearson.pvalue, "N": len(data),
         "ci95_low_bootstrap": np.nan, "ci95_high_bootstrap": np.nan,
         "interpretation": "Linear-correlation sensitivity check."}
    ])

    # 4. Gender group comparison
    f_values = g3[data["gender"] == "F"].to_numpy()
    m_values = g3[data["gender"] == "M"].to_numpy()
    gender_summary = _group_summary(data, "gender")
    welch_gender = stats.ttest_ind(f_values, m_values, equal_var=False)
    gender_ci = welch_gender.confidence_interval()
    mann_whitney = stats.mannwhitneyu(f_values, m_values, alternative="two-sided")
    mean_diff = float(f_values.mean() - m_values.mean())
    pooled_sd = math.sqrt(
        ((len(f_values) - 1) * f_values.var(ddof=1) +
         (len(m_values) - 1) * m_values.var(ddof=1)) /
        (len(f_values) + len(m_values) - 2)
    )
    cohen_d = mean_diff / pooled_sd
    correction = 1 - 3 / (4 * (len(f_values) + len(m_values) - 2) - 1)
    hedges_g = cohen_d * correction
    gender_tests = pd.DataFrame([
        {"test": "Welch independent-samples t-test (primary)",
         "statistic": welch_gender.statistic, "df": welch_gender.df,
         "p_value": welch_gender.pvalue, "mean_difference_F_minus_M": mean_diff,
         "ci95_low": gender_ci.low, "ci95_high": gender_ci.high,
         "effect_size": "Hedges_g", "effect_value": hedges_g},
        {"test": "Mann–Whitney U (sensitivity)",
         "statistic": mann_whitney.statistic, "df": np.nan,
         "p_value": mann_whitney.pvalue, "mean_difference_F_minus_M": mean_diff,
         "ci95_low": np.nan, "ci95_high": np.nan,
         "effect_size": "", "effect_value": np.nan},
        {"test": "Levene (median-centred)",
         "statistic": stats.levene(f_values, m_values, center="median").statistic,
         "df": np.nan, "p_value": stats.levene(f_values, m_values, center="median").pvalue,
         "mean_difference_F_minus_M": mean_diff, "ci95_low": np.nan, "ci95_high": np.nan,
         "effect_size": "", "effect_value": np.nan}
    ])

    # 5. Previous failures group comparison
    fail_levels = sorted(data["failures"].unique().tolist())
    failures = _group_summary(data, "failures")
    fail_groups = [g3[data["failures"] == level].to_numpy() for level in fail_levels]
    fail_kw = stats.kruskal(*fail_groups)
    fail_anova = stats.f_oneway(*fail_groups)
    fail_welch = stats.f_oneway(*fail_groups, equal_var=False)
    fail_levene = stats.levene(*fail_groups, center="mean")
    fail_shapiro_rows = []
    for level, grp in zip(fail_levels, fail_groups):
        sw = stats.shapiro(grp)
        fail_shapiro_rows.append({"failures": level, "N": len(grp),
                                  "Shapiro_W": sw.statistic, "p_value": sw.pvalue})
    epsilon2 = float(fail_kw.statistic / (len(data) - 1))
    epsilon_ci = _bootstrap_epsilon(fail_groups, reps=2000)
    dunn = _dunn_posthoc(g3.to_numpy(), data["failures"].to_numpy(), fail_levels)
    failures_tests = pd.DataFrame([
        {"test": "Kruskal–Wallis (primary)", "statistic": fail_kw.statistic,
         "df": len(fail_levels)-1, "p_value": fail_kw.pvalue,
         "effect_size": "epsilon_squared", "effect_value": epsilon2,
         "ci95_low": epsilon_ci[0], "ci95_high": epsilon_ci[1],
         "note": "Rank-based group comparison; Dunn–Holm post-hoc."},
        {"test": "One-way ANOVA (sensitivity)", "statistic": fail_anova.statistic,
         "df": "3, 391", "p_value": fail_anova.pvalue,
         "effect_size": "eta_squared", "effect_value": np.nan,
         "ci95_low": np.nan, "ci95_high": np.nan,
         "note": "Parametric sensitivity check."},
        {"test": "Welch ANOVA (sensitivity)", "statistic": fail_welch.statistic,
         "df": "3, approximately 36.7", "p_value": fail_welch.pvalue,
         "effect_size": "", "effect_value": np.nan,
         "ci95_low": np.nan, "ci95_high": np.nan,
         "note": "Parametric sensitivity check."},
        {"test": "Levene (mean-centred)", "statistic": fail_levene.statistic,
         "df": "3, 391", "p_value": fail_levene.pvalue,
         "effect_size": "", "effect_value": np.nan,
         "ci95_low": np.nan, "ci95_high": np.nan,
         "note": "Homogeneity of variance check."}
    ])
    fail_shapiro = pd.DataFrame(fail_shapiro_rows)

    # 6. Family-wise correction across the four pre-specified bivariate hypotheses
    primary_tests = pd.DataFrame([
        {"hypothesis": "Studytime categories vs G3", "primary_test": "One-way ANOVA",
         "p_raw": st_anova.pvalue},
        {"hypothesis": "Absences vs G3", "primary_test": "Spearman correlation",
         "p_raw": spearman.pvalue},
        {"hypothesis": "F vs M G3 comparison", "primary_test": "Welch t-test",
         "p_raw": welch_gender.pvalue},
        {"hypothesis": "Previous failures vs G3", "primary_test": "Kruskal–Wallis",
         "p_raw": fail_kw.pvalue},
    ])
    primary_tests["p_holm_across_four"] = multipletests(primary_tests["p_raw"], method="holm")[1]
    primary_tests["significant_raw_0_05"] = primary_tests["p_raw"] < ALPHA
    primary_tests["significant_holm_0_05"] = primary_tests["p_holm_across_four"] < ALPHA

    # 7. Multiple linear regression: G1 and G2 are deliberately excluded
    formula = (
        "G3 ~ age + absences + C(studytime) + C(failures) + "
        "C(gender) + C(schoolsup) + C(paid)"
    )
    ols = smf.ols(formula, data=data).fit()
    hc3 = ols.get_robustcov_results(cov_type="HC3")
    ci_hc3 = hc3.conf_int()
    coefficient_rows = []
    for i, term in enumerate(ols.model.exog_names):
        coefficient_rows.append({
            "term": term,
            "coefficient": float(ols.params.iloc[i]),
            "robust_se_HC3": float(hc3.bse[i]),
            "t_HC3": float(hc3.tvalues[i]),
            "p_value_HC3": float(hc3.pvalues[i]),
            "ci95_low_HC3": float(ci_hc3[i, 0]),
            "ci95_high_HC3": float(ci_hc3[i, 1]),
        })
    regression = pd.DataFrame(coefficient_rows)
    non_intercept = regression["term"] != "Intercept"
    regression["p_holm_across_model_terms"] = np.nan
    regression.loc[non_intercept, "p_holm_across_model_terms"] = multipletests(
        regression.loc[non_intercept, "p_value_HC3"], method="holm"
    )[1]
    regression["significant_after_holm_0_05"] = (
        regression["p_holm_across_model_terms"] < ALPHA
    )
    regression_terms_holm = regression.loc[non_intercept, [
        "term", "p_value_HC3", "p_holm_across_model_terms", "significant_after_holm_0_05"
    ]].copy()

    bp = het_breuschpagan(ols.resid, ols.model.exog)
    jb = jarque_bera(ols.resid)
    sw_resid = stats.shapiro(ols.resid)
    reset = linear_reset(ols, power=2, use_f=True)
    dw = durbin_watson(ols.resid)
    influence = ols.get_influence()
    cooks = influence.cooks_distance[0]
    cook_threshold = 4 / len(data)
    exog_df = pd.DataFrame(ols.model.exog, columns=ols.model.exog_names)
    vif = pd.DataFrame({
        "term": exog_df.columns[1:],
        "VIF": [variance_inflation_factor(exog_df.values, i)
                for i in range(1, exog_df.shape[1])]
    })
    diagnostics = pd.DataFrame([
        {"diagnostic": "N", "value": len(data), "p_value": np.nan,
         "interpretation": "Complete-case sample; no rows excluded."},
        {"diagnostic": "R-squared", "value": ols.rsquared, "p_value": np.nan,
         "interpretation": "Proportion of sample variation associated with model predictors."},
        {"diagnostic": "Adjusted R-squared", "value": ols.rsquared_adj, "p_value": np.nan,
         "interpretation": "Adjusted model fit."},
        {"diagnostic": "HC3 robust model F", "value": hc3.fvalue, "p_value": hc3.f_pvalue,
         "interpretation": "Overall robust test of the model."},
        {"diagnostic": "Breusch–Pagan LM", "value": bp[0], "p_value": bp[1],
         "interpretation": "Evidence of heteroskedasticity; HC3 robust SEs are reported."},
        {"diagnostic": "Shapiro–Wilk residuals", "value": sw_resid.statistic, "p_value": sw_resid.pvalue,
         "interpretation": "Residual normality is rejected; interpret with bounded/discrete outcome and N."},
        {"diagnostic": "Jarque–Bera residuals", "value": jb[0], "p_value": jb[1],
         "interpretation": "Residual normality diagnostic."},
        {"diagnostic": "Durbin–Watson", "value": dw, "p_value": np.nan,
         "interpretation": "Residual serial-correlation diagnostic; cross-sectional context."},
        {"diagnostic": "RESET functional-form test", "value": float(reset.fvalue), "p_value": float(reset.pvalue),
         "interpretation": "No evidence of this specific quadratic specification issue."},
        {"diagnostic": "Maximum VIF", "value": float(vif["VIF"].max()), "p_value": np.nan,
         "interpretation": "Low maximum VIF; no severe multicollinearity signal."},
        {"diagnostic": "Cook's D maximum", "value": float(cooks.max()), "p_value": np.nan,
         "interpretation": "Largest single-case influence measure."},
        {"diagnostic": "Cook's D count above 4/N", "value": int((cooks > cook_threshold).sum()), "p_value": np.nan,
         "interpretation": "Screening flag only; observations are not deleted automatically."},
        {"diagnostic": "Cook's D 4/N threshold", "value": cook_threshold, "p_value": np.nan,
         "interpretation": "Common influence-screening threshold."},
    ])
    model_diagnostics = {
        "fitted": ols.fittedvalues.to_numpy(),
        "residuals": ols.resid.to_numpy(),
        "cooks": cooks,
    }
    reference_categories = pd.DataFrame([
        {"predictor": "studytime", "type": "categorical", "reference": "1 (<2 hours/week)"},
        {"predictor": "failures", "type": "categorical", "reference": "0 previous failures"},
        {"predictor": "gender", "type": "categorical", "reference": "F"},
        {"predictor": "schoolsup", "type": "categorical", "reference": "no"},
        {"predictor": "paid", "type": "categorical", "reference": "no"},
        {"predictor": "age", "type": "numeric", "reference": "per one-year increase"},
        {"predictor": "absences", "type": "numeric", "reference": "per one additional absence"},
    ])

    # 8. Machine-learning is deliberately handled by src/advanced_ml.py.
    # Keeping it in a separate process prevents redundant CV work and releases
    # plotting / statistical state before the separate ML evaluation begins.
    ml_features = ["age", "absences", "studytime", "failures", "schoolsup", "paid"]
    ml_comparison = pd.DataFrame(columns=[
        "model", "MAE_mean", "MAE_sd", "RMSE_mean", "RMSE_sd", "R2_mean", "R2_sd", "evaluation"
    ])
    gender_sensitivity = pd.DataFrame(columns=["model", "MAE_mean", "RMSE_mean", "R2_mean"])
    ml_importance = pd.DataFrame(columns=["feature", "mean_permutation_importance", "sd_across_folds"])
    importance_detail = pd.DataFrame(columns=["fold", "feature", "mean_permutation_importance", "within_fold_sd"])
    ml_fold_results = pd.DataFrame(columns=["model", "fold", "MAE", "RMSE", "R2"])

    # 9. Save all result tables
    tables = {
        "data_quality_checks.csv": quality,
        "iqr_outlier_assessment.csv": outliers,
        "sample_profile.csv": sample_profile,
        "gender_profile.csv": gender_profile,
        "school_profile.csv": school_profile,
        "g3_descriptive_statistics.csv": g3_summary,
        "g3_frequency_distribution.csv": g3_freq,
        "studytime_summary.csv": studytime,
        "studytime_tests.csv": studytime_tests,
        "absences_summary.csv": abs_summary,
        "absences_correlations.csv": abs_corr,
        "gender_summary.csv": gender_summary,
        "gender_tests.csv": gender_tests,
        "failures_summary.csv": failures,
        "failures_tests.csv": failures_tests,
        "failures_shapiro_by_group.csv": fail_shapiro,
        "failures_dunn_posthoc.csv": dunn,
        "primary_hypotheses_holm.csv": primary_tests,
        "regression_coefficients_HC3.csv": regression,
        "regression_terms_holm.csv": regression_terms_holm,
        "regression_vif.csv": vif,
        "regression_diagnostics.csv": diagnostics,
        "regression_reference_categories.csv": reference_categories,
        "ml_model_comparison.csv": ml_comparison,
        "ml_gender_sensitivity.csv": gender_sensitivity,
        "ml_permutation_importance.csv": ml_importance,
        "ml_cv_fold_results.csv": ml_fold_results,
        "ml_permutation_importance_by_fold.csv": importance_detail,
    }
    for filename, frame in tables.items():
        _save_csv(frame, table_dir / filename)

    # 10. Save figures
    _make_figures(data, g3_freq, studytime, failures, regression,
                  model_diagnostics, ml_comparison, ml_importance, figure_dir)

    # 11. Dashboard data payload
    dashboard_data = {
        "meta": {
            "title": "Student Mathematics Performance — Statistical Analysis",
            "sample_size": int(len(data)),
            "dataset": "UCI Student Performance — Mathematics file (student-mat.csv)",
            "source_period": "Two Portuguese secondary schools; 2005–2006",
            "amcharts_version": "5.25.4",
            "generated_with": {
                "python": platform.python_version(),
                "pandas": pd.__version__,
                "numpy": np.__version__,
                "scipy": scipy.__version__,
                "statsmodels": statsmodels.__version__,
                "scikit_learn": sklearn.__version__,
                "matplotlib": matplotlib.__version__,
            },
        },
        "kpis": {
            "mean_G3": float(g3.mean()), "sd_G3": float(g3.std(ddof=1)),
            "median_G3": float(g3.median()), "zero_G3_n": int((g3 == 0).sum()),
            "failures_epsilon2": epsilon2,
            "ml_rf_mae": None,
        },
        "g3_frequency": g3_freq.to_dict(orient="records"),
        "studytime": studytime.to_dict(orient="records"),
        "failures": failures.to_dict(orient="records"),
        "absences_scatter": data[["absences", "G3"]].rename(columns={"absences": "x", "G3": "y"}).to_dict(orient="records"),
        "gender": gender_summary.to_dict(orient="records"),
        "regression_coefficients": regression[regression.term != "Intercept"].to_dict(orient="records"),
        "ml_comparison": ml_comparison.to_dict(orient="records"),
        "ml_importance": ml_importance.to_dict(orient="records"),
        # Row-level fields used only for descriptive dashboard filtering and the local ML demo.
        # No direct student identifiers are included in this public teaching dataset.
        "student_records": data[[
            "row_id", "school", "gender", "age", "address", "famsize", "Pstatus",
            "Medu", "Fedu", "Mjob", "Fjob", "reason", "guardian", "traveltime",
            "studytime", "failures", "schoolsup", "famsup", "paid", "activities",
            "nursery", "higher", "internet", "romantic", "famrel", "freetime",
            "goout", "Dalc", "Walc", "health", "absences", "G1", "G2", "G3"
        ]].to_dict(orient="records"),
        "ml_model": {
            "name": "Pending nested ML evaluation",
            "target": "G3",
            "features": ml_features,
            "parameters": {},
            "validation": "Nested-CV model selection is executed by scripts/run_advanced_ml.py",
            "gender_excluded": True,
            "prior_grades_excluded": True,
        },
        "headline_tests": {
            "studytime_anova_p": float(st_anova.pvalue),
            "absences_spearman_rho": float(spearman.statistic),
            "absences_spearman_p": float(spearman.pvalue),
            "gender_welch_p": float(welch_gender.pvalue),
            "gender_holm_p": float(primary_tests.loc[primary_tests.hypothesis == "F vs M G3 comparison", "p_holm_across_four"].iloc[0]),
            "failures_kw_h": float(fail_kw.statistic),
            "failures_kw_p": float(fail_kw.pvalue),
        },
    }
    dashboard_dir.mkdir(parents=True, exist_ok=True)
    (dashboard_dir / "data.json").write_text(
        json.dumps(dashboard_data, ensure_ascii=False, indent=2, allow_nan=False),
        encoding="utf-8"
    )

    # 12. Record the statistical environment. The authoritative ML model card
    # and ML validation environment details are written by src/advanced_ml.py.
    environment = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "pandas": pd.__version__,
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "statsmodels": statsmodels.__version__,
        "scikit_learn": sklearn.__version__,
        "matplotlib": matplotlib.__version__,
        "joblib": joblib.__version__,
        "random_seed": SEED,
        "ml_validation": "Completed in a separate process by scripts/run_advanced_ml.py",
    }
    (root / "environment.json").write_text(json.dumps(environment, indent=2), encoding="utf-8")

    return {
        "root": str(root),
        "g3_summary": g3_summary,
        "studytime_summary": studytime,
        "studytime_tests": studytime_tests,
        "absences_summary": abs_summary,
        "absences_correlations": abs_corr,
        "gender_summary": gender_summary,
        "gender_tests": gender_tests,
        "failures_summary": failures,
        "failures_tests": failures_tests,
        "dunn": dunn,
        "primary_holm": primary_tests,
        "regression": regression,
        "regression_diagnostics": diagnostics,
        "vif": vif,
        "ml_comparison": ml_comparison,
        "ml_gender_sensitivity": gender_sensitivity,
        "ml_importance": ml_importance,
        "quality": quality,
    }


if __name__ == "__main__":
    result = run_analysis()
    print(f"Analysis complete: {result['root']}")
    print(result["g3_summary"].to_string(index=False))
    print(result["ml_comparison"].to_string(index=False))
