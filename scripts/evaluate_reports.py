import json
from pathlib import Path

incident_dir = Path("data/incidents")
reports_dir = Path("reports")

total = 0
severity_correct = 0
root_cause_hit = 0
missing_reports = []

for incident_path in sorted(incident_dir.glob("inc-*.json")):
    if incident_path.name.endswith("-event.json"):
        continue

    with incident_path.open("r", encoding="utf-8") as f:
        incident_data = json.load(f)

    incident_id = incident_data["incident_id"]
    expected_severity = incident_data["ground_truth"]["expected_severity"]
    expected_root_cause = incident_data["ground_truth"]["expected_root_cause"]

    report_path = reports_dir / f"{incident_id}-report.json"
    if not report_path.exists():
        missing_reports.append(incident_id)
        continue

    with report_path.open("r", encoding="utf-8") as f:
        report_data = json.load(f)

    total += 1

    predicted_severity = report_data.get("severity")
    probable_causes = report_data.get("probable_causes", [])

    if predicted_severity == expected_severity:
        severity_correct += 1

    if expected_root_cause in probable_causes:
        root_cause_hit += 1

severity_accuracy = round((severity_correct / total) * 100, 2) if total else 0.0
root_cause_hit_rate = round((root_cause_hit / total) * 100, 2) if total else 0.0

print("Evaluation Summary")
print("==================")
print("evaluated_reports =", total)
print("severity_correct =", severity_correct)
print("root_cause_hit =", root_cause_hit)
print("severity_accuracy_pct =", severity_accuracy)
print("root_cause_hit_rate_pct =", root_cause_hit_rate)

if missing_reports:
    print("missing_reports =", missing_reports)
else:
    print("missing_reports = []")
