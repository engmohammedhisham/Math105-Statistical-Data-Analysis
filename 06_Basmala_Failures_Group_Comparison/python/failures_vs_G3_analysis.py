"""
Member 6 (Basmala Mahmoud) - Previous Failures vs. Final Math Grade (G3)
Math 105 | Group 1 | Dataset: UCI Student Performance (student-mat) -> student_math_clean.csv

Run (from this folder):  python failures_vs_G3_analysis.py [path/to/student_math_clean.csv]
Default data path: <repo root>/data/processed/student_math_clean.csv
Outputs: ../results/tables/results_failures.json, ../results/figures/boxplot_G3_by_failures.png,
         ../results/tables/*.csv (+ printed tables)
"""
import sys, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]                      # repository root (member folder sits one level below it)
path = sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "processed" / "student_math_clean.csv"
OUT_T = HERE.parent / "results" / "tables"; OUT_F = HERE.parent / "results" / "figures"
OUT_T.mkdir(parents=True, exist_ok=True); OUT_F.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(path)
rng = np.random.default_rng(105)
ALPHA = 0.05
levels = sorted(df["failures"].unique())
k = len(levels)
N = len(df)
groups = [df.loc[df.failures == l, "G3"].to_numpy(float) for l in levels]
res = {}

# ---------- 1. Frequency table ----------
f = df["failures"].value_counts().sort_index()
res["freq"] = [{"failures": int(l), "n": int(f[l]), "pct": float(f[l] / N * 100)} for l in levels]

# ---------- 2. Descriptives of G3 by failures ----------
desc = []
for l, g in zip(levels, groups):
    q1, med, q3 = np.percentile(g, [25, 50, 75])          # linear = Excel QUARTILE.INC
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    desc.append(dict(failures=int(l), n=len(g), mean=g.mean(), sd=g.std(ddof=1), median=med,
                     q1=q1, q3=q3, iqr=iqr, min=g.min(), max=g.max(),
                     zeros=int((g == 0).sum()), outliers_1_5IQR=int(((g < lo) | (g > hi)).sum()),
                     skew=float(stats.skew(g, bias=False))))
res["desc"] = desc
print(pd.DataFrame(desc).round(3).to_string(index=False))

# ---------- 3. Assumption checks ----------
res["levene_mean"] = dict(zip(["stat", "p"], map(float, stats.levene(*groups, center="mean"))))      # SPSS Levene
res["levene_median"] = dict(zip(["stat", "p"], map(float, stats.levene(*groups, center="median"))))  # Brown-Forsythe
res["shapiro"] = [dict(failures=int(l), W=float(stats.shapiro(g)[0]), p=float(stats.shapiro(g)[1]))
                  for l, g in zip(levels, groups)]
print("Levene:", res["levene_mean"], "| Brown-Forsythe:", res["levene_median"])

# ---------- 4. Overall tests ----------
# 4a Kruskal-Wallis (primary)
H, pH = stats.kruskal(*groups)
eps2 = H / (N - 1)                                  # epsilon-squared (rank-based)
def kw_eps(d):
    gs = [d.loc[d.failures == l, "G3"].to_numpy(float) for l in levels]
    return stats.kruskal(*gs)[0] / (len(d) - 1)
boot = [kw_eps(df.sample(N, replace=True, random_state=int(rng.integers(1e9)))) for _ in range(2000)]
res["kw"] = dict(H=float(H), df=k - 1, p=float(pH), eps2=float(eps2),
                 eps2_ci=[float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))])

# 4b classic one-way ANOVA (sensitivity)
F, pF = stats.f_oneway(*groups)
gm = df.G3.mean()
ssb = sum(len(g) * (g.mean() - gm) ** 2 for g in groups)
sst = ((df.G3 - gm) ** 2).sum()
ssw = sst - ssb
dfb, dfw = k - 1, N - k
eta2 = ssb / sst
omega2 = (ssb - dfb * ssw / dfw) / (sst + ssw / dfw)
def eta_b(d):
    gs = [d.loc[d.failures == l, "G3"].to_numpy(float) for l in levels]
    m = d.G3.mean()
    return sum(len(g) * (g.mean() - m) ** 2 for g in gs) / ((d.G3 - m) ** 2).sum()
bootE = [eta_b(df.sample(N, replace=True, random_state=int(rng.integers(1e9)))) for _ in range(2000)]
res["anova"] = dict(F=float(F), df1=dfb, df2=dfw, p=float(pF), ssb=float(ssb), ssw=float(ssw), sst=float(sst),
                    eta2=float(eta2), omega2=float(omega2),
                    eta2_ci=[float(np.percentile(bootE, 2.5)), float(np.percentile(bootE, 97.5))])

# 4c Welch ANOVA (sensitivity)
n_ = np.array([len(g) for g in groups]); m_ = np.array([g.mean() for g in groups]); v_ = np.array([g.var(ddof=1) for g in groups])
w = n_ / v_; mw = (w * m_).sum() / w.sum()
A = (w * (m_ - mw) ** 2).sum() / (k - 1)
Bc = 1 + 2 * (k - 2) / (k ** 2 - 1) * ((1 - w / w.sum()) ** 2 / (n_ - 1)).sum()
Fw = A / Bc
df2w = (k ** 2 - 1) / (3 * ((1 - w / w.sum()) ** 2 / (n_ - 1)).sum())
res["welch"] = dict(F=float(Fw), df1=k - 1, df2=float(df2w), p=float(stats.f.sf(Fw, k - 1, df2w)))

# 4d monotonic trend (ordinal factor)
rho, prho = stats.spearmanr(df.failures, df.G3)
res["spearman"] = dict(rho=float(rho), p=float(prho))
print("KW", res["kw"]); print("ANOVA", res["anova"]); print("Welch", res["welch"]); print("Spearman", res["spearman"])

# ---------- 5. Post-hoc ----------
pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
# Dunn (primary post-hoc) with Holm + Bonferroni
ranks = stats.rankdata(df.G3.to_numpy(float))
mr = [ranks[df.failures.to_numpy() == l].mean() for l in levels]
_, tc = np.unique(df.G3, return_counts=True)
tie = (tc ** 3 - tc).sum()
sig2 = (N * (N + 1) / 12 - tie / (12 * (N - 1)))
dunn = []
for i, j in pairs:
    z = (mr[i] - mr[j]) / np.sqrt(sig2 * (1 / n_[i] + 1 / n_[j]))
    dunn.append(dict(a=int(levels[i]), b=int(levels[j]), z=float(z), p_raw=float(2 * stats.norm.sf(abs(z)))))
pr = np.array([d["p_raw"] for d in dunn]); order = np.argsort(pr); holm = np.empty(len(pr)); run = 0
for r, idx in enumerate(order):
    run = max(run, (len(pr) - r) * pr[idx]); holm[idx] = min(1, run)
for d, h in zip(dunn, holm):
    d["p_holm"] = float(h); d["p_bonf"] = float(min(1, d["p_raw"] * len(pairs)))
res["dunn"] = dunn
# Games-Howell and Tukey (parametric validation)
gh = []
for i, j in pairs:
    diff = m_[i] - m_[j]; se = np.sqrt(v_[i] / n_[i] + v_[j] / n_[j])
    dfp = (v_[i] / n_[i] + v_[j] / n_[j]) ** 2 / ((v_[i] / n_[i]) ** 2 / (n_[i] - 1) + (v_[j] / n_[j]) ** 2 / (n_[j] - 1))
    q = abs(diff) / se * np.sqrt(2); p = stats.studentized_range.sf(q, k, dfp)
    qc = stats.studentized_range.ppf(0.95, k, dfp)
    gh.append(dict(a=int(levels[i]), b=int(levels[j]), diff=float(diff), p=float(p),
                   lo=float(diff - qc / np.sqrt(2) * se), hi=float(diff + qc / np.sqrt(2) * se)))
res["games_howell"] = gh
tk = stats.tukey_hsd(*groups); ci = tk.confidence_interval(0.95)
res["tukey"] = [dict(a=int(levels[i]), b=int(levels[j]), diff=float(m_[i] - m_[j]), p=float(tk.pvalue[i, j]),
                     lo=float(ci.low[i, j]), hi=float(ci.high[i, j])) for i, j in pairs]

# ---------- 6. Sensitivity: merge adjacent sparse categories (0, 1, 2+) - ONLY if agreed with team leader ----------
df["failures_3cat"] = df.failures.clip(upper=2)
g3c = [df.loc[df.failures_3cat == l, "G3"].to_numpy(float) for l in [0, 1, 2]]
H3, p3 = stats.kruskal(*g3c)
res["merged"] = dict(n=[len(g) for g in g3c], mean=[float(g.mean()) for g in g3c], sd=[float(g.std(ddof=1)) for g in g3c],
                     median=[float(np.median(g)) for g in g3c], H=float(H3), p=float(p3), eps2=float(H3 / (N - 1)))
print("Merged 0/1/2+:", res["merged"])

# ---------- 7. Boxplot ----------
fig, ax = plt.subplots(figsize=(8, 5.5), dpi=200)
bp = ax.boxplot(groups, positions=range(k), widths=0.55, patch_artist=True, showmeans=True,
                meanprops=dict(marker="D", markerfacecolor="white", markeredgecolor="black", markersize=6),
                medianprops=dict(color="black", linewidth=1.8),
                flierprops=dict(marker="o", markersize=4, markerfacecolor="none", markeredgecolor="gray"))
for patch, c in zip(bp["boxes"], ["#4C78A8", "#72B7B2", "#F2A65A", "#E4572E"]):
    patch.set_facecolor(c); patch.set_alpha(0.85)
ax.set_xticks(range(k)); ax.set_xticklabels([f"{int(l)}\n(n = {len(g)})" for l, g in zip(levels, groups)])
ax.set_xlabel("Number of previous class failures (failures)"); ax.set_ylabel("Final mathematics grade (G3, 0-20)")
ax.set_title("Final Math Grade (G3) by Number of Previous Failures", fontweight="bold")
ax.set_ylim(-1, 21); ax.grid(axis="y", alpha=0.3)
fig.text(0.99, 0.005, "Diamond = mean; line = median; circles = Tukey outliers (1.5 x IQR)",
         ha="right", fontsize=7.5, color="dimgray")
plt.tight_layout(rect=(0, 0.02, 1, 1)); plt.savefig(OUT_F / "boxplot_G3_by_failures.png"); plt.close()

json.dump(res, open(OUT_T / "results_failures.json", "w"), indent=2)

# ---------- 8. Editable CSV tables ----------
pd.DataFrame(res["freq"]).round(3).to_csv(OUT_T / "frequency_failures.csv", index=False)
pd.DataFrame(res["desc"]).round(3).to_csv(OUT_T / "g3_by_failures.csv", index=False)
chk = [dict(check="Levene (mean-based)", statistic=res["levene_mean"]["stat"], p=res["levene_mean"]["p"]),
       dict(check="Brown-Forsythe (median-based)", statistic=res["levene_median"]["stat"], p=res["levene_median"]["p"])]
chk += [dict(check=f"Shapiro-Wilk, failures = {d['failures']}", statistic=d["W"], p=d["p"]) for d in res["shapiro"]]
pd.DataFrame(chk).to_csv(OUT_T / "assumption_checks.csv", index=False)
ov = [dict(test="Kruskal-Wallis (primary)", statistic=res["kw"]["H"], df=res["kw"]["df"], p=res["kw"]["p"],
           effect_size="epsilon2", effect=res["kw"]["eps2"], ci_low=res["kw"]["eps2_ci"][0], ci_high=res["kw"]["eps2_ci"][1]),
      dict(test="One-way ANOVA (sensitivity)", statistic=res["anova"]["F"], df=f"{res['anova']['df1']}, {res['anova']['df2']}",
           p=res["anova"]["p"], effect_size="eta2", effect=res["anova"]["eta2"], ci_low=res["anova"]["eta2_ci"][0], ci_high=res["anova"]["eta2_ci"][1]),
      dict(test="Welch ANOVA (sensitivity)", statistic=res["welch"]["F"], df=f"{res['welch']['df1']}, {res['welch']['df2']:.2f}", p=res["welch"]["p"]),
      dict(test="Spearman rho (trend)", statistic=res["spearman"]["rho"], df=N, p=res["spearman"]["p"])]
pd.DataFrame(ov).to_csv(OUT_T / "overall_tests.csv", index=False)
pd.DataFrame(res["dunn"]).to_csv(OUT_T / "posthoc_dunn.csv", index=False)
pd.DataFrame(res["games_howell"]).to_csv(OUT_T / "posthoc_games_howell.csv", index=False)
pd.DataFrame(res["tukey"]).to_csv(OUT_T / "posthoc_tukey.csv", index=False)
pd.DataFrame([dict(group=g, n=a, mean=b, sd=c, median=d) for g, a, b, c, d in
              zip(["0", "1", "2+"], res["merged"]["n"], res["merged"]["mean"], res["merged"]["sd"], res["merged"]["median"])]
             ).to_csv(OUT_T / "sensitivity_merged_0_1_2plus.csv", index=False)
print("saved: results_failures.json, boxplot_G3_by_failures.png, CSV tables")
