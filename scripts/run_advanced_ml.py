from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from advanced_ml import run_advanced_ml

result = run_advanced_ml(PROJECT_ROOT)
print("ML validation completed.")
print(result["summary"].to_string(index=False))
print(f"Final fitted model: {result['final_model_name']}")
