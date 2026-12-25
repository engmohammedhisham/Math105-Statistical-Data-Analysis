from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from analysis_pipeline import run_analysis

result = run_analysis(PROJECT_ROOT)
print("Statistical analysis completed.")
print(result["g3_summary"].to_string(index=False))
