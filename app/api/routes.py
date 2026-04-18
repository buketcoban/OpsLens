import json
from pathlib import Path

from fastapi import APIRouter, HTTPException

from app.schemas.incident import Incident
from app.analyzer.pipeline import analyze_incident
from app.storage.local_store import save_report_local
from app.storage.report_reader import load_report_local

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok", "service": "OpsLens"}


@router.get("/incidents/{incident_id}/report")
def get_incident_report(incident_id: str):
    try:
        report = load_report_local(incident_id)
        return report.model_dump()
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Report not found for incident_id={incident_id}")


@router.get("/incidents/{incident_id}/markdown")
def get_incident_markdown(incident_id: str):
    try:
        report = load_report_local(incident_id)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Report not found for incident_id={incident_id}")

    markdown = f"""# Incident Report: {report.incident_id}

## Summary
{report.summary}

## Severity
{report.severity}

## Probable Causes
""" + "\n".join([f"- {cause}" for cause in report.probable_causes]) + f"""

## Confidence
{report.confidence}

## Recommended Next Steps
""" + "\n".join([f"- {step}" for step in report.recommended_next_steps]) + f"""

## Review Required
{report.review_required}
"""
    return {"incident_id": report.incident_id, "markdown": markdown}


@router.post("/incidents/analyze")
def analyze_incident_from_file(payload: dict):
    incident_id = payload.get("incident_id")

    if not incident_id:
        raise HTTPException(status_code=400, detail="incident_id is required")

    incident_path = Path("data/incidents") / f"{incident_id}.json"

    if not incident_path.exists():
        raise HTTPException(status_code=404, detail=f"Incident file not found: {incident_path}")

    with incident_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    incident = Incident(**data)
    report = analyze_incident(incident)
    save_report_local(report)

    return report.model_dump()
