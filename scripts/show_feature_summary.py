import json
import sys
from pathlib import Path

from app.schemas.incident import Incident
from app.analyzer.feature_extractor import extract_features

if len(sys.argv) != 2:
    print("Usage: PYTHONPATH=. python scripts/show_feature_summary.py <incident_json_path>")
    sys.exit(1)

path = Path(sys.argv[1])

with path.open("r", encoding="utf-8") as f:
    data = json.load(f)

incident = Incident(**data)
features = extract_features(incident)

print("incident_id =", features.incident_id)
print("multi_signal_anomaly =", features.multi_signal_anomaly)
print("isolated_anomaly =", features.isolated_anomaly)
print("feature_summary =", features.feature_summary)
