import json
from pathlib import Path

from app.schemas.incident import Incident
from app.analyzer.feature_extractor import extract_features

incident_dir = Path("data/incidents")

for path in sorted(incident_dir.glob("*.json")):
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    incident = Incident(**data)
    features = extract_features(incident)

    print("=" * 60)
    print("file =", path.name)
    print("incident_id =", features.incident_id)
    print("multi_signal_anomaly =", features.multi_signal_anomaly)
    print("isolated_anomaly =", features.isolated_anomaly)
    print("feature_summary =", features.feature_summary)
