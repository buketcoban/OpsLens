import json
import sys
from pathlib import Path

from app.schemas.incident import Incident
from app.analyzer.pipeline import analyze_incident
from app.storage.local_store import save_report_local

if len(sys.argv) != 2:
    print("Usage: PYTHONPATH=. python scripts/analyze_incident.py <incident_json_path>")
    sys.exit(1)

incident_path = Path(sys.argv[1])

with incident_path.open("r", encoding="utf-8") as f:
    data = json.load(f)

incident = Incident(**data)
report = analyze_incident(incident)

output_path = save_report_local(report)

print(report.model_dump_json(indent=2))
print(f"\nSaved report to: {output_path}")
