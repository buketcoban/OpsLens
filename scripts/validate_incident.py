import json
import sys
from pathlib import Path

from app.schemas.incident import Incident

if len(sys.argv) != 2:
    print("Usage: PYTHONPATH=. python scripts/validate_incident.py <incident_json_path>")
    sys.exit(1)

path = Path(sys.argv[1])

with path.open("r", encoding="utf-8") as f:
    data = json.load(f)

incident = Incident(**data)

print("VALID")
print("incident_id =", incident.incident_id)
print("service =", incident.service)
print("scenario =", incident.ground_truth.scenario)
print("expected_severity =", incident.ground_truth.expected_severity)
