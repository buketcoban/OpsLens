import json
import sys
from pathlib import Path

from app.schemas.event import IncidentEvent
from app.schemas.incident import Incident
from app.analyzer.pipeline import analyze_incident
from app.storage.local_store import save_report_local


if len(sys.argv) != 2:
    print("Usage: PYTHONPATH=. python scripts/process_incident_event.py <event_json_path>")
    sys.exit(1)

event_path = Path(sys.argv[1])

with event_path.open("r", encoding="utf-8") as f:
    event_data = json.load(f)

event = IncidentEvent(**event_data)

incident_id = event.detail.get("incident_id")
if not incident_id:
    raise ValueError("incident_id missing in event detail")

incident_path = Path("data/incidents") / f"{incident_id}.json"
if not incident_path.exists():
    raise FileNotFoundError(f"Incident file not found: {incident_path}")

with incident_path.open("r", encoding="utf-8") as f:
    incident_data = json.load(f)

incident = Incident(**incident_data)
report = analyze_incident(incident)
output_path = save_report_local(report)

print("Processed event for incident_id =", incident_id)
print("Saved report to =", output_path)
print(report.model_dump_json(indent=2))
