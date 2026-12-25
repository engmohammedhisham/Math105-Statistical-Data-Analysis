from __future__ import annotations
import json
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import joblib
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "models" / "g3_model_selection_pipeline.joblib"
FEATURES = ["age", "absences", "studytime", "failures", "schoolsup", "paid"]
VALID_CATEGORIES = {
    "studytime": {1, 2, 3, 4},
    "failures": {0, 1, 2, 3},
    "schoolsup": {"yes", "no"},
    "paid": {"yes", "no"},
}

if not MODEL_PATH.is_file():
    raise FileNotFoundError(f"Final fitted ML model not found: {MODEL_PATH}. Run py scripts/run_project.py first.")

MODEL = joblib.load(MODEL_PATH)
DASHBOARD_DATA_PATH = PROJECT_ROOT / "dashboard" / "data.json"
DASHBOARD_DATA = json.loads(DASHBOARD_DATA_PATH.read_text(encoding="utf-8"))
MODEL_MAE = float(DASHBOARD_DATA["kpis"].get("ml_selected_mae", DASHBOARD_DATA["kpis"].get("ml_rf_mae", 0.0)))
TRAINING_N = int(DASHBOARD_DATA["meta"]["sample_size"])
MODEL_NAME = str(DASHBOARD_DATA.get("ml_model", {}).get("name", "RandomForestRegressor"))
MODEL_VALIDATION = str(DASHBOARD_DATA.get("ml_model", {}).get("validation", "Cross-validation"))


class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

    def _send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split("?", 1)[0] == "/api/health":
            self._send_json(200, {"status": "ok", "model_loaded": MODEL is not None, "model": MODEL_NAME, "validation_mae": MODEL_MAE, "validation": MODEL_VALIDATION})
            return
        return super().do_GET()

    def do_POST(self):
        if self.path.split("?", 1)[0] != "/api/predict":
            self._send_json(404, {"error": "Endpoint not found."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 16_384:
                self._send_json(400, {"error": "Invalid request size."})
                return
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            if not isinstance(payload, dict) or set(payload) != set(FEATURES):
                self._send_json(400, {"error": f"Send exactly these fields: {', '.join(FEATURES)}."})
                return

            values = {
                "age": int(payload["age"]),
                "absences": int(payload["absences"]),
                "studytime": int(payload["studytime"]),
                "failures": int(payload["failures"]),
                "schoolsup": str(payload["schoolsup"]),
                "paid": str(payload["paid"]),
            }
            if not 15 <= values["age"] <= 22:
                raise ValueError("Age must be between 15 and 22, matching the observed dataset range.")
            if not 0 <= values["absences"] <= 75:
                raise ValueError("Absences must be between 0 and 75, matching the observed dataset range.")
            for field, allowed in VALID_CATEGORIES.items():
                if values[field] not in allowed:
                    raise ValueError(f"Invalid value for {field}.")

            row = pd.DataFrame([{field: values[field] for field in FEATURES}], columns=FEATURES)
            prediction = float(MODEL.predict(row)[0])
            self._send_json(200, {
                "prediction": prediction,
                "validation_mae": MODEL_MAE,
                "training_sample_size": TRAINING_N,
                "model": MODEL_NAME,
                "target": "G3",
                "validation": MODEL_VALIDATION,
                "note": "Exploratory academic demonstration only; not for individual student decisions.",
            })
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            self._send_json(400, {"error": str(exc)})
        except Exception as exc:
            self._send_json(500, {"error": f"Prediction failed: {type(exc).__name__}: {exc}"})

    def log_message(self, format, *args):
        # Keep the local console concise while retaining normal request visibility.
        print(f"[{self.log_date_time_string()}] {format % args}")


def main() -> None:
    port = 8000
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    server = ThreadingHTTPServer(("127.0.0.1", port), DashboardHandler)
    print("Math 105 dashboard server is running.")
    print(f"Dashboard: http://127.0.0.1:{port}/dashboard/")
    print(f"Model API: http://127.0.0.1:{port}/api/health")
    print(f"Loaded model: {MODEL_NAME} | nested-CV MAE: {MODEL_MAE:.3f}")
    print("Local-only server. Keep this window open while using the dashboard.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down dashboard server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
