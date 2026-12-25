from pathlib import Path
import gc
import json
import sys

import matplotlib.pyplot as plt
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from analysis_pipeline import run_analysis
from advanced_ml import run_advanced_ml

print("[1/3] Running statistical analysis...", flush=True)
result = run_analysis(PROJECT_ROOT)
plt.close("all")
gc.collect()
print("[1/3] Statistical analysis finished.", flush=True)

print("[2/3] Running nested ML validation...", flush=True)
ml_result = run_advanced_ml(PROJECT_ROOT)
plt.close("all")
gc.collect()
print("[2/3] Nested ML validation finished.", flush=True)

print("[3/3] Building integrated dashboard...", flush=True)
sys.path.insert(0, str(PROJECT_ROOT / "dashboard"))
from build_dashboard import build_dashboard

build_dashboard(PROJECT_ROOT)
print("[3/3] Dashboard build finished.", flush=True)

ml_summary = pd.read_csv(PROJECT_ROOT / "results" / "tables" / "ml_nested_cv_summary.csv")
payload = json.loads((PROJECT_ROOT / "dashboard" / "data.json").read_text(encoding="utf-8"))

print("\nPROJECT PIPELINE COMPLETED")
print(f"Project root: {PROJECT_ROOT}")
print("Updated: statistical tables, diagnostics, figures, nested ML models, model card, dashboard data and integrated dashboard.")
print("\nG3 descriptive summary:")
print(result["g3_summary"].to_string(index=False))
print("\nNested-CV model comparison:")
print(ml_summary.to_string(index=False))
print(f"\nFinal fitted model selected on all records: {payload['ml_model']['name']}")
print("\nStart the integrated dashboard and local prediction API:")
print("  py scripts/dashboard_server.py")
