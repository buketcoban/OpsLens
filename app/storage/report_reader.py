import json
from pathlib import Path

from app.schemas.report import IncidentReport


def load_report_local(incident_id: str, reports_dir: str = "reports") -> IncidentReport:
    report_path = Path(reports_dir) / f"{incident_id}-report.json"

    with report_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    return IncidentReport(**data)
