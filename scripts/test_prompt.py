import json
import sys
from pathlib import Path

from app.schemas.incident import Incident
from app.analyzer.feature_extractor import extract_features
from app.analyzer.rule_engine import build_hypothesis
from app.llm.prompt_builder import build_incident_prompt

if len(sys.argv) != 2:
    print("Usage: PYTHONPATH=. python scripts/test_prompt.py <incident_json_path>")
    sys.exit(1)

path = Path(sys.argv[1])

with path.open("r", encoding="utf-8") as f:
    data = json.load(f)

incident = Incident(**data)
features = extract_features(incident)
hypothesis = build_hypothesis(features)

prompt = build_incident_prompt(incident, features, hypothesis)

print(prompt)
