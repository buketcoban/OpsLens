import json
import sys
from pathlib import Path

from app.schemas.report import IncidentReport
from app.storage.s3_store import upload_report_s3

if len(sys.argv) != 2:
    print("Usage: PYTHONPATH=. python scripts/upload_report.py <report_json_path>")
    sys.exit(1)

report_path = Path(sys.argv[1])

with report_path.open("r", encoding="utf-8") as f:
    data = json.load(f)

report = IncidentReport(**data)
s3_key = upload_report_s3(report)

print("Uploaded to S3 key:", s3_key)
