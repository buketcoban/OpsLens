import json
from pathlib import Path

from app.schemas.incident import Incident
from app.analyzer.feature_extractor import extract_features
from app.analyzer.rule_engine import build_hypothesis

incident_dir = Path("data/incidents")

for path in sorted(incident_dir.glob("*.json")):
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    incident = Incident(**data)
    features = extract_features(incident)
    hypothesis = build_hypothesis(features)

    print("=" * 60)
    print("file =", path.name)
    print("incident_id =", hypothesis.incident_id)
    print("severity_hint =", hypothesis.severity_hint)
    print("root_cause_candidates =", hypothesis.root_cause_candidates)
    print("false_positive_likelihood =", hypothesis.false_positive_likelihood)
    print("review_required =", hypothesis.review_required)
