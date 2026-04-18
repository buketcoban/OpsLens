import json
from pathlib import Path

from app.schemas.report import IncidentReport


def save_report_local(report: IncidentReport, reports_dir: str = "reports") -> str:
    output_dir = Path(reports_dir)
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / f"{report.incident_id}-report.json"

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(report.model_dump(), f, indent=2, ensure_ascii=False)

    return str(output_path)
