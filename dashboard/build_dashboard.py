from pathlib import Path
import json

def build_dashboard(project_root: str | Path | None = None) -> Path:
    root = Path(project_root).resolve() if project_root else Path(__file__).resolve().parents[1]
    dashboard = root / "dashboard"
    template_path = dashboard / "index.template.html"
    data_path = dashboard / "data.json"
    output_path = dashboard / "index.html"

    template = template_path.read_text(encoding="utf-8")
    payload = json.loads(data_path.read_text(encoding="utf-8"))
    data_js = json.dumps(payload, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    html = template.replace("__DASHBOARD_DATA__", data_js)
    output_path.write_text(html, encoding="utf-8")
    return output_path

if __name__ == "__main__":
    print(build_dashboard())
