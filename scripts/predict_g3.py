from __future__ import annotations
import argparse
from pathlib import Path
import sys

import joblib
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "models" / "g3_model_selection_pipeline.joblib"
FEATURES = ["age", "absences", "studytime", "failures", "schoolsup", "paid"]

def predict_g3(values: dict) -> float:
    missing = set(FEATURES) - set(values)
    extra = set(values) - set(FEATURES)
    if missing:
        raise ValueError(f"Missing required fields: {sorted(missing)}")
    if extra:
        raise ValueError(f"Unexpected fields: {sorted(extra)}")
    row = pd.DataFrame([{key: values[key] for key in FEATURES}])
    model = joblib.load(MODEL_PATH)
    return float(model.predict(row)[0])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Demonstration-only prediction from the exploratory Math 105 model."
    )
    parser.add_argument("--age", type=int, required=True)
    parser.add_argument("--absences", type=int, required=True)
    parser.add_argument("--studytime", type=int, choices=[1,2,3,4], required=True)
    parser.add_argument("--failures", type=int, choices=[0,1,2,3], required=True)
    parser.add_argument("--schoolsup", choices=["yes","no"], required=True)
    parser.add_argument("--paid", choices=["yes","no"], required=True)
    args = parser.parse_args()
    features = vars(args)
    prediction = predict_g3(features)
    print(f"Predicted G3: {prediction:.2f} / 20")
    print("Academic demonstration only — not for decisions about individual students.")
